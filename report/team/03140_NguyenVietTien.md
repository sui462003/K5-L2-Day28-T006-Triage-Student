# Báo cáo cá nhân · Day 28

- MSSV: 03140
- Họ và tên: Nguyễn Viết Tiến
- Mã nhóm và vai trò: T-006 — P1 · Trưởng đánh giá

## Việc đã thực hiện

- Dẫn chặng T2: chạy `python -m evalkit --metrics all` cho cả v1 và v2, kiểm tra độ nhạy với `--iou 0.5` và `--consecutive-idsw`, đối chiếu 100% với số công bố của đội mô hình và hoàn thiện `ket-qua/metrics_repro.md`.
- Dẫn chặng T3: cắt lát recall v1 và v2 theo khoảng cách, class 1–5, số điểm LiDAR, vị trí theo frame, khoảng đứt `ego=null` và phát hiện lỗi lệch 1 frame ở `sequence_03` (f22–30) cùng 4 cửa sổ mất cung góc LiDAR; ghi đầy đủ tử số/mẫu số trong `ket-qua/slices.md`.
- Tham gia T4 phân loại 8 episode trong `ket-qua/triage.json` và phản biện chéo ≥ 5 episode của thành viên khác.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Khi cắt lát chéo class 5 × khoảng cách, phát hiện 100% số hộp class 5 bị v2 bỏ sót thêm (210/210 hộp) tập trung ở 10–20 m (−72,9 điểm %) và 20–35 m (−70,5 điểm %); đồng thời ở `sequence_03` f22–30 recall tụt còn 7,6% (9/118) ở cả hai bản do lệch đúng 1 frame.
- **Điều đã học:** Cắt lát theo nhiều chiều và luôn ghi kèm tử số/mẫu số giúp phát hiện ngay những lỗ hổng cực lớn bị che giấu dưới chỉ số gộp, đồng thời tách rạch ròi lỗi mô hình mới phát sinh (v2 ≠ v1) với lỗi dữ liệu/quy trình nền (v2 = v1).
