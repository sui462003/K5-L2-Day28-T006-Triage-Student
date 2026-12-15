# Báo cáo cá nhân · Day 28

- MSSV: 03059
- Họ và tên: Nguyễn Minh Đức
- Mã nhóm và vai trò: T-006 — P3 · Trưởng sửa nhãn

## Việc đã thực hiện

- Dẫn chặng T5: quét toàn bộ 5 sequence tìm các lỗi nhãn có bằng chứng LiDAR chắc chắn, tuyển chọn đúng 30 thao tác có giá trị khôi phục cao nhất vào `ket-qua/fixes.csv` (9 `delete_label` xóa 45 hộp nhãn ma 0 điểm, 6 `set_size` khôi phục kích thước từ chính frame đầu chưa hỏng và độ trải LiDAR, 3 `set_class` sửa 19 hộp sai class, 12 `set_yaw` xoay lại đúng hướng chuyển động ego-motion).
- Kiểm tra tính hợp lệ từng dòng theo thứ tự áp dụng trước mốc nộp phút 110 và lập danh mục các lỗi nhãn ngoài giới hạn 30 thao tác đưa vào [group_report.md](group_report.md).
- Tham gia T4 phân loại 8 episode trong `ket-qua/triage.json` và phản biện chéo ≥ 5 episode.

## Kiểm chứng và điều đã học

- **Kết quả đã kiểm:** Kiểm tra các cặp nhãn chồng lặp và nhãn ma cho thấy 9 track nhãn ma có 0 điểm LiDAR ở cách 17–30 m ngoài cung mù cảm biến và kích thước cứng nhắc cả 5 frame; còn 6 track phình kích thước đều có các frame đầu kích thước bình thường khớp độ trải điểm LiDAR BEV (3,8–4,5 m).
- **Điều đã học:** Sửa nhãn trung thực phải dựa trên điểm LiDAR, chuyển động bù ego và tính nhất quán nội tại của chính track nhãn — tuyệt đối không sao chép từ dự đoán mô hình vì sẽ làm sai lệch tập đánh giá độc lập.
