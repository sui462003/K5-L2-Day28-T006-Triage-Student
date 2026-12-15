#!/usr/bin/env python3
"""CVAT Pre-Submit 3D Track Health & Sensor-Sync Auditor (Nhóm T-006 — Day 28).

Chạy độc lập chỉ cần Python 3.10+ và numpy (tái sử dụng evalkit).
Không dùng dự đoán mô hình để sửa nhãn; chỉ dùng labels.csv, support.csv,
ego.json và bev_points.json để phát hiện lỗi nhãn (LBL), vùng mù cảm biến (SNS)
và lệch frame quy trình (PRC) trước khi đóng job CVAT.

Cách chạy:
  python src/tinh-nang/track_health_audit.py --all
  python src/tinh-nang/track_health_audit.py --seq sequence_01
"""
from __future__ import annotations

import argparse
import base64
import json
import math
import sys
import time
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parents[2]
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from evalkit.core import SEQS, _track_rows, find_pack, iou_bev, load_seq, wrap

# Ngưỡng kích thước vật lý tham chiếu theo hướng dẫn cuboid (l_min, l_max, w_min, w_max, h_min, h_max)
CLASS_SIZE_BOUNDS = {
    1: (3.2, 5.2, 1.4, 2.2, 1.2, 2.0),   # Ô tô con
    2: (4.6, 11.0, 1.9, 3.3, 1.8, 3.6),  # Xe tải nhỏ / van
    3: (6.0, 14.5, 2.2, 3.5, 2.4, 4.0),  # Xe buýt / tải lớn
    4: (1.0, 2.8, 0.4, 1.2, 0.8, 1.9),   # Xe máy / xe đạp
    5: (0.2, 1.2, 0.2, 1.1, 1.0, 2.1),   # Người đi bộ
}


def decode_bev_points(pack: Path, seq_name: str) -> list[np.ndarray]:
    raw = json.loads((pack / seq_name / "bev_points.json").read_text(encoding="utf-8"))
    sc = float(raw.get("scale_m", 0.1))
    out = []
    for s_b64 in raw["frames"]:
        if not s_b64:
            out.append(np.zeros((0, 2), float))
        else:
            out.append((np.frombuffer(base64.b64decode(s_b64), dtype="<i2").astype(float) * sc).reshape(-1, 2))
    return out


def detect_sensor_blackouts(bev_frames: list[np.ndarray]) -> dict[int, tuple[float, float]]:
    """Phát hiện cung góc phương vị >= 50° mất hoàn toàn điểm LiDAR (5°/ô)."""
    out: dict[int, tuple[float, float]] = {}
    for f, xy in enumerate(bev_frames):
        if len(xy) == 0:
            out[f] = (0.0, 360.0)
            continue
        ang = np.degrees(np.arctan2(xy[:, 1], xy[:, 0])) % 360.0
        bins = np.histogram(ang, bins=72, range=(0.0, 360.0))[0]
        zeros = [k * 5 for k, c in enumerate(bins) if c == 0]
        if len(zeros) < 10:
            continue
        runs, cur = [], [zeros[0]]
        for a in zeros[1:]:
            if a == cur[-1] + 5:
                cur.append(a)
            else:
                runs.append((cur[0], cur[-1] + 5))
                cur = [a]
        runs.append((cur[0], cur[-1] + 5))
        big = [r for r in runs if r[1] - r[0] >= 50]
        if big:
            best = max(big, key=lambda r: r[1] - r[0])
            out[f] = (float(best[0]), float(best[1]))
    return out


def count_bev_in_boxes(xy: np.ndarray, boxes: np.ndarray) -> float:
    if len(xy) == 0 or len(boxes) == 0:
        return 0.0
    counts = []
    for b in boxes:
        dx, dy = xy[:, 0] - b[0], xy[:, 1] - b[1]
        c, s = math.cos(-b[6]), math.sin(-b[6])
        lx = c * dx - s * dy
        ly = s * dx + c * dy
        counts.append(int(((np.abs(lx) <= b[3] / 2) & (np.abs(ly) <= b[4] / 2)).sum()))
    return float(np.median(counts))


def detect_frame_shift(seq: dict, bev_frames: list[np.ndarray], blackouts: dict) -> list[int]:
    """Phát hiện frame (ngoài vùng mù) có nhãn L(f) lệch sang đám mây điểm LiDAR của frame f+1 (PRC)."""
    L = seq["labels"]
    shifted = []
    for f in range(seq["n_frames"] - 1):
        if f in blackouts:
            continue
        li = np.flatnonzero(L["frame"] == f)
        if len(li) < 4:
            continue
        med_cur = count_bev_in_boxes(bev_frames[f], L["box"][li])
        med_next = count_bev_in_boxes(bev_frames[f + 1], L["box"][li])
        if med_cur == 0.0 and med_next >= 1.0:
            shifted.append(f)
    return shifted


def audit_sequence(seq_name: str, pack: Path) -> dict:
    seq = load_seq(seq_name, pack, v1=False)
    bev = decode_bev_points(pack, seq_name)
    L = seq["labels"]
    lt = _track_rows(L)

    # 1. SNS: vùng mù cung góc LiDAR
    blackouts = detect_sensor_blackouts(bev)
    bo_summary = None
    if blackouts:
        fs = sorted(blackouts)
        a0 = min(v[0] for v in blackouts.values())
        a1 = max(v[1] for v in blackouts.values())
        bo_summary = {"f0": fs[0], "f1": fs[-1], "n_frames": len(fs), "arc_deg": [a0, a1]}

    # 2. PRC: phát hiện lệch frame nhãn so với LiDAR
    shifted_frames = detect_frame_shift(seq, bev, blackouts)
    shifted_set = set(shifted_frames)

    # 3. LBL: 5 nhóm kiểm tra sức khỏe track (chỉ dùng labels + LiDAR + ego)
    ghosts, size_drifts, yaw_flips, cls_mismatches, duplicates = [], [], [], [], []

    for tid, rows in lt.items():
        fs = [int(L["frame"][r]) for r in rows]
        pts = [seq["support"].get(("label", int(L["frame"][r]), tid), (-1, -1))[0] for r in rows]
        dists = [seq["support"].get(("label", int(L["frame"][r]), tid), (-1, -1))[1] for r in rows]
        lwh = L["box"][rows, 3:6]
        cls_mode = int(np.bincount(L["cls"][rows]).argmax())

        # 3a. Nhãn ma (ghost): >= 4 frame, kích thước cố định, <= 1 điểm LiDAR, ngoài shift
        const_lwh = len(rows) >= 4 and bool(np.allclose(lwh, lwh[0], atol=1e-4))
        if cls_mode != 5 and const_lwh and max(pts) <= 1 and not any(f in shifted_set for f in fs):
            ghosts.append({
                "seq": seq_name, "track": tid, "f0": fs[0], "f1": fs[-1],
                "n_frames": len(rows), "dist_med": round(float(np.median(dists)), 1),
                "max_pts": max(pts),
            })

        # 3b. Phình kích thước (phình đồng thời >= 2 trục so với frame đầu chưa hỏng trên class 1)
        if cls_mode == 1 and len(rows) >= 4:
            base = lwh[0]
            ratios = lwh / np.maximum(base, 1e-3)
            bad_idx = np.flatnonzero((ratios[:, 0] >= 1.15) & (ratios[:, 1] >= 1.15) & (ratios.max(axis=1) >= 1.28))
            if len(bad_idx) >= 2 and base[0] <= 4.7 and base[1] <= 2.2:
                size_drifts.append({
                    "seq": seq_name, "track": tid, "n_bad": int(len(bad_idx)),
                    "ref_lwh": [round(float(x), 2) for x in base],
                    "bad_lwh_med": [round(float(x), 2) for x in np.median(lwh[bad_idx], 0)],
                })

        # 3c. Lật hướng 180° ngược vector chuyển động đã bù ego (xe chạy nhanh > 5 m/s, ngược > 165° suốt >= 3 frame)
        flipped_frames = []
        for idx_r, r in enumerate(rows):
            f = int(L["frame"][r])
            if idx_r > 0 and int(L["frame"][rows[idx_r - 1]]) == f - 1 and seq["ego"][f] is not None:
                ra = rows[idx_r - 1]
                p = seq["ego"][f] @ np.array([L["box"][ra, 0], L["box"][ra, 1], 1.0])
                dx, dy = L["box"][r, 0] - p[0], L["box"][r, 1] - p[1]
                dt = (seq["ts"][f] - seq["ts"][f - 1]) / 1000.0
                speed = math.hypot(dx, dy) / dt if dt > 0 else 0.0
                if speed > 5.0:
                    motion_ang = math.atan2(dy, dx)
                    diff_deg = abs(math.degrees(float(wrap(L["box"][r, 6] - motion_ang))))
                    if diff_deg > 160.0 and cls_mode == 1:
                        flipped_frames.append({
                            "f": f,
                            "yaw_deg": round(math.degrees(float(L["box"][r, 6])), 1),
                            "motion_deg": round(math.degrees(motion_ang), 1),
                            "fix_yaw_rad": round(float(wrap(L["box"][r, 6] + math.pi)), 3),
                        })
        if len(flipped_frames) >= 3:
            yaw_flips.append({
                "seq": seq_name, "track": tid, "n_bad": len(flipped_frames),
                "frames": [x["f"] for x in flipped_frames],
            })

        # 3d. Sai class so với kích thước vật lý (ví dụ class 2 nhưng kích thước đúng chuẩn ô tô con class 1)
        med = np.median(lwh, 0)
        if cls_mode == 2 and len(rows) >= 4 and med[0] < 4.55 and med[1] < 1.90 and med[2] < 1.70:
            cls_mismatches.append({
                "seq": seq_name, "track": tid, "n_frames": len(rows),
                "cur_cls": cls_mode, "suggest_cls": 1,
                "med_lwh": [round(float(x), 2) for x in med],
            })

    # 3e. Hộp nhãn chồng lặp trên cùng frame (IoU >= 0,7)
    seen_pairs = set()
    for f in range(seq["n_frames"]):
        li = np.flatnonzero(L["frame"] == f)
        for a in range(len(li)):
            for b in range(a + 1, len(li)):
                v = iou_bev(L["box"][li[a]], L["box"][li[b]])
                if v >= 0.7:
                    pair = tuple(sorted((int(L["id"][li[a]]), int(L["id"][li[b]]))))
                    if pair not in seen_pairs:
                        seen_pairs.add(pair)
                        duplicates.append({"seq": seq_name, "pair": list(pair), "first_frame": f, "iou": round(float(v), 3)})

    return {
        "seq": seq_name,
        "n_boxes": int(len(L["id"])),
        "n_tracks": len(lt),
        "blackout": bo_summary,
        "shifted_frames": shifted_frames,
        "ghosts": ghosts,
        "size_drifts": size_drifts,
        "yaw_flips": yaw_flips,
        "cls_mismatches": cls_mismatches,
        "duplicates": duplicates,
    }


def main(argv=None):
    ap = argparse.ArgumentParser(description="CVAT Pre-Submit 3D Track Health & Sensor-Sync Auditor")
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument("--all", action="store_true", help="Quét cả 5 sequence")
    g.add_argument("--seq", metavar="SEQ", help="Quét một sequence (vd: sequence_01)")
    ap.add_argument("--pack", help="Đường dẫn student_pack/ (mặc định tự tìm)")
    ap.add_argument("--json", action="store_true", help="Xuất kết quả JSON")
    args = ap.parse_args(argv)

    t0 = time.perf_counter()
    pack = find_pack(args.pack)
    targets = SEQS if args.all else [args.seq]
    reports = [audit_sequence(s, pack) for s in targets]
    elapsed = time.perf_counter() - t0

    if args.json:
        print(json.dumps({"elapsed_sec": round(elapsed, 3), "reports": reports}, indent=2, ensure_ascii=False))
        return

    tot_boxes = sum(r["n_boxes"] for r in reports)
    tot_tracks = sum(r["n_tracks"] for r in reports)
    tot_bo = sum(1 for r in reports if r["blackout"])
    tot_sh = sum(len(r["shifted_frames"]) for r in reports)
    tot_ghost = sum(len(r["ghosts"]) for r in reports)
    tot_sz = sum(len(r["size_drifts"]) for r in reports)
    tot_yaw = sum(len(r["yaw_flips"]) for r in reports)
    tot_cls = sum(len(r["cls_mismatches"]) for r in reports)
    tot_dup = sum(len(r["duplicates"]) for r in reports)

    print(f"=== CVAT 3D TRACK HEALTH & SENSOR-SYNC AUDITOR (Nhóm T-006) ===")
    print(f"Đã quét {len(reports)} sequence | {tot_boxes} hộp nhãn | {tot_tracks} track trong {elapsed:.2f} giây\n")
    for r in reports:
        bo = f"f{r['blackout']['f0']}-f{r['blackout']['f1']} [{r['blackout']['arc_deg'][0]:.0f}°..{r['blackout']['arc_deg'][1]:.0f}°]" if r["blackout"] else "không"
        sh = f"f{min(r['shifted_frames'])}-f{max(r['shifted_frames'])} ({len(r['shifted_frames'])}f)" if r["shifted_frames"] else "không"
        print(f"[{r['seq']}] SNS mù: {bo:<24} | PRC lệch frame: {sh}")
        print(f"   LBL: nhãn ma={len(r['ghosts'])}, phình size={len(r['size_drifts'])}, lật yaw 180°={len(r['yaw_flips'])}, sai class={len(r['cls_mismatches'])}, trùng hộp IoU≥0,7={len(r['duplicates'])}")
        for g in r["ghosts"]:
            print(f"     - [GHOST]  L{g['track']} f{g['f0']}-f{g['f1']} ({g['n_frames']}f, d={g['dist_med']}m, max_pts={g['max_pts']})")
        for d in r["size_drifts"]:
            print(f"     - [SIZE]   L{d['track']} ({d['n_bad']}f phình): gốc {d['ref_lwh']} -> phình {d['bad_lwh_med']}")
        for y in r["yaw_flips"]:
            print(f"     - [YAW]    L{y['track']} ({y['n_bad']}f lật 180°): frames {y['frames']}")
        for c in r["cls_mismatches"]:
            print(f"     - [CLASS]  L{c['track']} ({c['n_frames']}f): cls {c['cur_cls']} -> gợi ý {c['suggest_cls']} (lwh={c['med_lwh']})")
    print(f"\nTỔNG KẾT: {tot_bo} vùng mù SNS | {tot_sh} frame lệch PRC | "
          f"{tot_ghost} nhãn ma + {tot_sz} phình size + {tot_yaw} lật yaw + {tot_cls} sai class + {tot_dup} cặp trùng LBL")


if __name__ == "__main__":
    main()
