# Báo cáo cá nhân · Day 28

- MSSV: 03159
- Họ và tên: Phạm Thanh Tùng
- Mã nhóm và vai trò: T-006 — P5 · Điều phối (Nhóm trưởng)

## Việc đã thực hiện

- Khởi tạo quy trình làm việc nhóm, phân công 5 vai trò và chốt mã nhóm `T-006` trong [TEAM.md](../../TEAM.md), kiểm tra sẵn sàng gói dữ liệu qua `check_setup.py`.
- Điều phối tiến độ 6 chặng, rà soát quy tắc bảo mật dữ liệu VinFast (giữ `student_pack/` ngoài Git, không chèn ảnh BEV/bản đồ nhiệt vào báo cáo hay slide) và kiểm tra danh sách stage trước các mốc tag `fixes-d28` (phút 110) và `nop-d28` (phút 135).
- Tham gia T4 phân loại 8 episode trong `ket-qua/triage.json` và phản biện chéo ít nhất 5 episode của các thành viên khác; tham gia rà soát cuối [group_report.md](group_report.md), `ket-qua/decision.md` và phần nâng cao `ket-qua/cvat_features.md`.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Đối chiếu trực tiếp 6.816 hộp nhãn giữa v1 và v2 cho thấy v2 mất 245 TP (recall 83,4% → 79,8%), trong đó 210/245 TP (85,7%) là người đi bộ (class 5) ở dải 10–35 m (recall sụp từ 90,8% xuống 19,4%), và recall có trọng số an toàn giảm tới −7,39 điểm % (83,57% → 76,18%).
- **Điều đã học:** Không bao giờ chấp nhận một con số tổng hợp duy nhất hay kết luận định tính ("do nhãn"); phải tái lập chỉ số, cắt lát có tử số/mẫu số và kiểm chứng bằng bằng chứng số từ LiDAR trước khi ra quyết định phát hành mô hình.
