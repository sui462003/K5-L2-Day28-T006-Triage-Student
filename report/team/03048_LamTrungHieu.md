# Báo cáo cá nhân · Day 28

- MSSV: 03048
- Họ và tên: Lâm Trung Hiếu
- Mã nhóm và vai trò: T-006 — P4 · Trưởng báo cáo

## Việc đã thực hiện

- Dẫn chặng T6: tổng hợp số liệu từ T2–T5 để hoàn thiện báo cáo một trang [group_report.md](group_report.md) và bảng quyết định `ket-qua/decision.md`.
- Tính toán và phân tích chỉ số **Recall có trọng số theo class** (class 5 = 3, class 4 = 2, class 1–3 = 1; đồng thời kiểm độ nhạy với bộ trọng số 2/1) cho cả v1 và v2, đối chiếu với recall thường và báo IDSW riêng.
- Tham gia T4 phân loại 8 episode trong `ket-qua/triage.json`, phản biện chéo ≥ 5 episode và hỗ trợ tổng hợp danh sách tính năng nâng cao `ket-qua/cvat_features.md`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Với bộ trọng số an toàn (class 5 = 3, class 4 = 2, class 1–3 = 1), recall có trọng số giảm từ 83,57% (7.672/9.180) ở v1 xuống 76,18% (6.993/9.180) ở v2 (−7,39 điểm %), gấp đôi mức giảm recall thường (−3,59 điểm %), tạo cơ sở vững chắc cho quyết định **Rework** với điều kiện định lượng rõ ràng.
- **Điều đã học:** Việc nêu rõ giới hạn suy luận (không nhân thẳng tỉ lệ mẫu 40 phân tầng của v2 để chia chênh lệch recall v1→v2 mà phải so trực tiếp trên cùng hộp/frame) giúp báo cáo đứng vững trước câu hỏi chất vấn của đội mô hình.
