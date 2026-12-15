# Tái lập số liệu — Nhóm T-006

Lệnh đã chạy (dán nguyên văn):

```sh
python -m evalkit --metrics all --v1
python -m evalkit --metrics all
python -m evalkit --metrics all --v1 --iou 0.5
python -m evalkit --metrics all --iou 0.5
python -m evalkit --metrics all --v1 --consecutive-idsw
python -m evalkit --metrics all --consecutive-idsw
```

## Gộp 5 sequence

| Chỉ số | Bản | Đội mô hình công bố | Nhóm đo | Chênh lệch | Tử số / mẫu số | Giải thích chênh lệch |
| --- | --- | --- | --- | --- | --- | --- |
| Recall | v1 | 83,4% | 83,4% (83,38%) | 0,0 điểm % | 5.683 / 6.816 | Khớp hoàn toàn (chỉ làm tròn 1 chữ số thập phân từ 0,8338). |
| Recall | v2 | 79,8% | 79,8% (79,78%) | 0,0 điểm % | 5.438 / 6.816 | Khớp hoàn toàn (giảm 3,59 điểm %, tương ứng mất 245 TP). |
| Precision | v1 | 96,8% | 96,8% (96,83%) | 0,0 điểm % | 5.683 / 5.869 | Khớp hoàn toàn. |
| Precision | v2 | 95,9% | 95,9% (95,86%) | 0,0 điểm % | 5.438 / 5.673 | Khớp hoàn toàn (giảm 0,97 điểm %). |
| IDSW | v1 | 49 | 49 | 0 | 49 sự kiện (đếm trên mọi lần khớp của cùng track nhãn, không yêu cầu frame liền kề) | Khớp hoàn toàn với giao thức công bố. |
| IDSW | v2 | 94 | 94 | 0 | 94 sự kiện (tăng +45 sự kiện, +91,8% so với v1) | Khớp hoàn toàn với giao thức công bố. |
| Frag | v1 | 207 | 207 | 0 | 207 đoạn đứt (tổng số đoạn khớp liên tiếp trừ 1 trên mỗi track nhãn có ≥ 1 khớp) | Khớp hoàn toàn với giao thức công bố. |
| Frag | v2 | 225 | 225 | 0 | 225 đoạn đứt (tăng +18 so với v1) | Khớp hoàn toàn với giao thức công bố. |

Recall = TP / số hộp nhãn. Precision = TP / số hộp dự đoán. IDSW và Frag là số đếm sự kiện theo đúng giao thức gộp 5 sequence (`cộng tử số và mẫu số rồi mới chia`).

## Theo sequence (v1)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1.662 | 1.450 | 1.431 | 86,1% (1.431/1.662) | 98,7% (1.431/1.450) | 18 | 57 |
| sequence_02 | 1.079 | 987 | 987 | 91,5% (987/1.079) | 100,0% (987/987) | 0 | 26 |
| sequence_03 | 1.155 | 1.006 | 869 | 75,2% (869/1.155) | 86,4% (869/1.006) | 12 | 33 |
| sequence_04 | 1.422 | 1.125 | 1.110 | 78,1% (1.110/1.422) | 98,7% (1.110/1.125) | 10 | 50 |
| sequence_05 | 1.498 | 1.301 | 1.286 | 85,8% (1.286/1.498) | 98,8% (1.286/1.301) | 9 | 41 |
| **Gộp** | **6.816** | **5.869** | **5.683** | **83,4% (5.683/6.816)** | **96,8% (5.683/5.869)** | **49** | **207** |

## Theo sequence (v2)

| Sequence | Số hộp nhãn | Số hộp dự đoán | TP | Recall | Precision | IDSW | Frag |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| sequence_01 | 1.662 | 1.378 | 1.350 | 81,2% (1.350/1.662) | 98,0% (1.350/1.378) | 25 | 62 |
| sequence_02 | 1.079 | 941 | 931 | 86,3% (931/1.079) | 98,9% (931/941) | 11 | 32 |
| sequence_03 | 1.155 | 969 | 825 | 71,4% (825/1.155) | 85,1% (825/969) | 22 | 34 |
| sequence_04 | 1.422 | 1.099 | 1.071 | 75,3% (1.071/1.422) | 97,5% (1.071/1.099) | 20 | 54 |
| sequence_05 | 1.498 | 1.286 | 1.261 | 84,2% (1.261/1.498) | 98,1% (1.261/1.286) | 16 | 43 |
| **Gộp** | **6.816** | **5.673** | **5.438** | **79,8% (5.438/6.816)** | **95,9% (5.438/5.673)** | **94** | **225** |

## Giao thức đã kiểm và kiểm tra độ nhạy

- **Ngưỡng IoU:** BEV IoU ≥ 0,3 (mặc định).
- **Cách khớp:** Tham lam (greedy) theo cặp có BEV IoU cao nhất trước.
- **Có xét class không:** Không (`class_agnostic = true`). Điều này che giấu lỗi nhầm class (ví dụ v2 nhận nhầm ô tô `cls 1` sang `cls 2`).
- **Cách gộp sequence:** Micro-pooling (cộng tổng TP và tổng GT/Pred của cả 5 sequence trước khi chia).
- **Kiểm tra độ nhạy giao thức (thay đổi từng yếu tố):**
  - Đổi ngưỡng sang `--iou 0.5`: Recall v1 = **82,1% (5.598/6.816)** → v2 = **78,6% (5.359/6.816)** (vẫn giảm **-3,5 điểm %**, mất 239 TP); Precision v1 = 95,4% → v2 = 94,5%; IDSW tăng từ **48 → 92** (+44). Kết luận v2 suy giảm nặng không phụ thuộc ngưỡng IoU.
  - Đổi cách đếm sang `--consecutive-idsw` (chỉ tính đổi ID ở 2 frame liền kề): IDSW v1 = **27** → v2 = **51** (+24 sự kiện, tăng **+88,9%**). Tỷ lệ tăng IDSW gần gấp đôi ở v2 giữ nguyên.
  - **Bất thường nổi bật ngay từ bảng theo sequence:** Precision của `sequence_03` thấp đột biến ở **cả hai bản** (`86,4%` v1 và `85,1%` v2, trong khi 4 sequence còn lại đều đạt `97,5%–100,0%`), và `sequence_02` tăng IDSW từ **0 (v1) → 11 (v2)** dù là sequence sạch nhất. Điều này chứng tỏ có vấn đề riêng ở `sequence_03` ảnh hưởng chung cả 2 bản, đồng thời có lỗi mô hình mới phát sinh ở v2 trên tất cả 5 sequence.
