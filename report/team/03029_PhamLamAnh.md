# Báo cáo cá nhân · Day 28

- MSSV: 03029
- Họ và tên: Phạm Lâm Anh
- Mã nhóm và vai trò: T-006 — P2 · Trưởng phân loại

## Việc đã thực hiện

- Dẫn chặng T4: xuất mẫu cố định 40 episode theo mã nhóm `T-006` (`ket-qua/sample40.json`), chia đều mẫu cho 5 thành viên và tổ chức phản biện chéo các ca ranh giới.
- Hợp nhất, rà soát xung đột, kiểm tra đủ 40/40 episode có mã nguyên nhân hợp lệ (`MDL: 22`, `SNS: 8`, `PRC: 5`, `LBL: 5`) và 40/40 bằng chứng chứa số liệu định lượng cụ thể trong `ket-qua/triage.json`.
- Phối hợp kiểm chứng phân biệt `MDL` vs `PRC` vs `SNS` vs `LBL` bằng cách so sánh đồng thời v1, v2, góc phương vị cung mù LiDAR và mức chồng lặp nhãn.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Trên 7 episode `size` của mẫu 40 (đều thuộc class 3), dù nhiều episode nằm gần khoảng đứt (`near_gap=true`), so sánh với v1 và độ trải LiDAR BEV chứng minh cả 7 đều là lỗi `MDL` (v2 co chiều dài xuống ~0,62× nhãn, trong khi v1 đạt 0,998×) chứ không phải `PRC` hay `LBL`.
- **Điều đã học:** Không được gán nguyên nhân hàng loạt theo loại episode hay dấu hiệu đơn lẻ như `near_gap`; dùng episode làm đơn vị phân tích kết hợp kiểm chứng đa nguồn (LiDAR + v1 vs v2 + ngữ cảnh cùng frame) giúp tránh kết luận sai nguyên nhân gốc.
