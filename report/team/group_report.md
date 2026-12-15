# Báo cáo gửi đội mô hình — Nhóm T-006

Chỉ ghi số liệu tổng hợp và mã thao tác; không chứa ảnh, nhãn gốc hay số liệu từng hộp của dữ liệu VinFast.

## Kết luận ngắn (2 câu)

Tuyên bố của đội mô hình rằng *"nhãn dữ liệu là nguyên nhân chính khiến v2 giảm recall và v2 ổn định hơn ở xe lớn"* **không được số liệu ủng hộ**: **85,7% mức sụt recall (210/245 TP)** đến từ việc v2 bỏ sót nghiêm trọng **người đi bộ (class 5) ở cự ly 10–35 m** (tụt từ 90,8% xuống 19,4%), IDSW tăng gần gấp đôi (49 → 94), và xe buýt (class 3) bị co chiều dài xuống còn 0,619× nhãn. Nhóm đề xuất **Rework (không phát hành v2)**, đồng thời sửa lỗi quy trình lệch 1 frame ở `sequence_03` (f22–30), tách vùng mù cảm biến LiDAR khỏi tập đánh giá và làm sạch các lỗi nhãn xác nhận được bằng LiDAR.

## Suy giảm recall và phân loại nguyên nhân

Recall gộp **v1 = 83,4% (5.683 / 6.816)**, **v2 = 79,8% (5.438 / 6.816)**. Chênh lệch = **−3,6 điểm phần trăm (−245 TP)**. Precision giảm từ 96,8% (5.683/5.869) xuống 95,9% (5.438/5.673); IDSW tăng từ **49 → 94 (+45, +91,8%)**; Frag tăng từ 207 → 225 (+18).

| Nguyên nhân | Số episode trong mẫu v2 | Tỷ lệ trong mẫu 40 | Đặc trưng chính phát hiện được |
| --- | ---: | ---: | --- |
| **MDL** (Mô hình) | **22** | **55,0%** | v2 bỏ sót class 5 (10–35 m), co chiều dài class 3 (~0,62×), hoán đổi ID 2 xe song song, lật hướng 180° trên class 4–5. |
| **SNS** (Cảm biến) | **8** | **20,0%** | 4 cửa sổ mất cung góc LiDAR ~115°–120° kéo dài 13–15 frame (0 điểm trong hộp, v1 & v2 miss/reset ID giống nhau). |
| **PRC** (Quy trình) | **5** | **12,5%** | Lệch đồng bộ đúng 1 frame ở `sequence_03` (f22–30, recall 7,6% cả v1/v2) và gap dài 13,5 s gây 100% reset ID. |
| **LBL** (Nhãn) | **5** | **12,5%** | Nhãn ma 0 điểm đứng yên, thiếu nhãn trên xe tải dày điểm, hộp nhãn chồng lặp khác class (IoU 0,88–0,995). |
| **Tổng mẫu số** | **40** | **100,0%** | Mẫu cố định `sample40.json` của mã nhóm `T-006` (ưu tiên 24 episode `id/cls/yaw/size` + 16 `miss/fp` ≥ 3 frame). |

**Giới hạn khi quy phần suy giảm recall:** Mẫu 40 episode chỉ đại diện phân tầng cho tập 1.009 episode lỗi của **v2** (ưu tiên các loại lỗi cấu trúc `id/cls/yaw/size` và `miss/fp` dài ≥ 3 frame), nên **không được nhân thẳng tỉ lệ mẫu 40 để chia −3,6 điểm % recall**. Để tách riêng phần chênh lệch v1 → v2, nhóm đối chiếu trực tiếp **từng cặp hộp và frame giống hệt nhau** trên toàn bộ 6.816 hộp nhãn: v2 không bắt thêm được hộp nào so với v1 (`0` hộp), và để mất đúng **245 TP**, gồm **210 hộp class 5 (100% nằm ở dải 10–35 m)**, 21 hộp class 1 và 14 hộp class 4; **243/245 hộp (99,2%) có ≥ 8 điểm LiDAR** (204 hộp ≥ 25 điểm). Do đó gần như toàn bộ phần suy giảm −3,6 điểm % từ v1 sang v2 là do **MDL**, còn **SNS** (888 hộp `< 8` điểm: recall 8,2% v1 vs 8,0% v2), **PRC** (`sequence_03` f22–30: recall 7,6% cả 2 bản) và **LBL** là nguyên nhân nền kéo thấp **cả hai bản như nhau**.

## Căn cứ sửa nhãn (`ket-qua/fixes.csv` — 30 thao tác)

Mọi thao tác đều căn cứ vào **số điểm LiDAR, độ trải cụm điểm BEV, khung chưa bị hỏng của chính track nhãn và vector hướng chuyển động đã bù ego** — tuyệt đối không sao chép từ dự đoán v2:

- **Dòng 1–9 (`delete_label`, 9 thao tác → xóa 45 hộp nhãn ma):** 9 track dài đúng 5 frame (`sequence_01`: L1174, L1291, L1414; `sequence_04`: L1201, L1347, L1365; `sequence_05`: L1215, L1223, L1582) đều có kích thước cố định tuyệt đối cả 5 frame, cách 17–30 m nhưng có **0 điểm LiDAR** (trừ 1 frame có 1 điểm nhiễu) và 0 điểm lân cận 2,5 m.
- **Dòng 10–15 (`set_size`, 6 thao tác → khôi phục kích thước 6 track ô tô):** 6 track class 1 (`sequence_01`: L1111, L1294; `sequence_04`: L1348, L1351; `sequence_05`: L1305, L1420) bị phình đột ngột ~1,35× (lên 5,4–6,1 m × 2,3–2,7 m) ở các frame sau; nhóm khôi phục về kích thước từ chính các frame đầu chưa hỏng của track đó, khớp độ trải điểm LiDAR BEV (3,8–4,5 m × 1,5–1,8 m).
- **Dòng 16–18 (`set_class`, 3 thao tác → sửa 19 hộp sai class):** 3 track (`sequence_01`: L1116, L1196; `sequence_05`: L1199) gắn nhầm class 2 (xe tải/van) nhưng kích thước thực và cụm điểm LiDAR là ô tô con class 1 (`4,19–4,44 × 1,69–1,80 × 1,40–1,58 m`).
- **Dòng 19–30 (`set_yaw`, 12 thao tác → sửa 12 frame lật ngược 180°):** 3 track (`sequence_01` L1244 f23–27; `sequence_04` L1378 f45–48; `sequence_05` L1426 f32–34) bị lật yaw đột ngột ~179° ngược hướng chuyển động đo bằng ego-motion; nhóm xoay lại đúng `+π` rad khớp hướng chuyển động và các frame lân cận.
- **Khuyến nghị phần lỗi nhãn vượt trần 30 thao tác / không có lệnh sửa:** (1) bổ sung 10 hộp nhãn bị thiếu trên các vật thể LiDAR dày điểm (tới 1.946–2.952 điểm) hiện đang tạo `fp` dài 3–6 frame ở cả v1 và v2 (như `01-fp-P20206-33`); (2) sửa nốt 10 frame lật hướng 180° còn lại (`sequence_01` L1121 f0–4 và `sequence_05` L1424 f31–35); (3) kiểm tra và hợp nhất các cặp hộp nhãn chồng khít IoU > 0,88 khác class (`sequence_01` L1339/L1350, L1385/L1404/L1434; `sequence_05` L1447/L1459).
- **Mức khôi phục nhãn từ coach:** Đã nộp `ket-qua/fixes.csv` (30 thao tác) tại tag `fixes-d28`; chờ điểm tổng hợp công bố từ coach.

## Phát hiện và ưu tiên xử lý

| # | Nguyên nhân gốc | Bằng chứng (số) | Khuyến nghị | Ưu tiên |
| --- | --- | --- | --- | --- |
| 1 | **MDL** — Sụp recall người đi bộ (class 5) ở 10–35 m | Recall class 5 tụt **−40,2 điểm %** (84,5% → 44,3%); riêng dải 10–20 m tụt **−72,9 điểm %** (91,5% → 18,6%) và 20–35 m tụt **−70,5 điểm %** (90,3% → 19,9%), chiếm **210/245 TP** mất thêm. | Chặn phát hành v2; kiểm tra lại anchor/ngưỡng score/augment của class 5 trong vùng 10–35 m và kiểm thử hồi quy bắt buộc trước khi release. | **P0 (Khẩn cấp)** |
| 2 | **MDL** — Co chiều dài xe lớn (class 3) & hoán đổi ID tracker | Trung vị `l_v2 / l_nhãn` của class 3 là **0,619** (v1 là **0,998**; `size` episode tăng 6 → 36); IDSW tăng **49 → 94 (+91,8%)** với nhiều cặp hoán đổi ID 2 xe song song ở cự ly 6,8–43 m. | Sửa hồi quy chiều dài `l` của class 3 và hàm gán liên kết (association/cost matrix) trong tracker v2; bổ sung kiểm thử kích thước và IDSW song song. | **P0 (Khẩn cấp)** |
| 3 | **PRC** — Lệch 1 frame `sequence_03` (f22–30) & gap 13,5 s | Đoạn `sequence_03` f22–30 sau gap f21 có recall **7,6% (9/118)** ở cả v1/v2, dịch 1 frame khôi phục khớp 85%–100%; 2 gap 13,5 s gây **100% reset ID** (`3/3` và `1/1`). | Thêm bước kiểm đồng bộ timestamp nhãn–LiDAR tự động sau mọi khoảng đứt trong pipeline và tách segment theo `ego=null` khi đánh giá tracker. | **P1 (Cao)** |
| 4 | **SNS** — 4 cửa sổ mất cung góc LiDAR ~115°–120° | `sequence_01` (f40–54), `03` (f38–50), `04` (f10–24), `05` (f38–52) mất trắng điểm LiDAR theo cung cố định; nhóm `< 8` điểm có recall chỉ **8,2% / 8,0% (73 / 71 trên 888)** ở cả v1/v2. | Gắn cờ sức khỏe cảm biến theo cung phương vị trước khi đưa vào benchmark; loại các hộp 0 điểm do lỗi cảm biến khỏi KPI mô hình. | **P1 (Cao)** |
| 5 | **LBL** — Nhãn ma, phình size, sai class, lật yaw, thiếu nhãn | Đã xác nhận 9 track nhãn ma (45 hộp), 6 track phình size, 3 track sai class, 5 track lật yaw 180° (22 frame), 10 track thiếu nhãn dày điểm và các cụm hộp chồng lặp IoU > 0,88. | Áp dụng 30 thao tác trong `fixes.csv`, hoàn tất phần còn lại bằng QC tự động kiểm điểm LiDAR, ổn định kích thước và độ chồng lặp trước khi chốt tập đánh giá. | **P2 (Trung bình)** |

## Recall có trọng số theo class

Vì mức độ rủi ro an toàn giao thông không đồng đều giữa các nhóm đối tượng, nhóm chọn bộ trọng số dương ưu tiên **đối tượng dễ bị tổn thương (VRU)**: **class 5 (Người đi bộ) = 3**, **class 4 (Xe máy/xe đạp) = 2**, **class 1, 2, 3 (Ô tô, xe tải, xe buýt) = 1**, áp dụng đồng nhất cho cả v1 và v2 (BEV IoU ≥ 0,3).

| Phiên bản | Tổng trọng số hộp nhãn đã khớp | Tổng trọng số mọi hộp nhãn | Recall có trọng số | Recall thường | IDSW (báo riêng) |
| --- | ---: | ---: | ---: | ---: | ---: |
| **v1** | 7.672 | 9.180 | **83,57%** | 83,38% (5.683/6.816) | **49** |
| **v2** | 6.993 | 9.180 | **76,18%** | 79,78% (5.438/6.816) | **94** |
| **Chênh lệch (v2 − v1)** | **−679** | — | **−7,39 điểm %** | −3,59 điểm % | **+45 (+91,8%)** |

*(Kiểm tra độ nhạy với bộ trọng số nhẹ hơn `class 4–5 = 2, class 1–3 = 1`: recall có trọng số vẫn giảm mạnh từ **83,52% (7.231/8.658)** xuống **78,10% (6.762/8.658)**, tức **−5,42 điểm %**).*

So với recall thường (−3,59 điểm %), **recall có trọng số an toàn sụt sâu gấp đôi (−7,39 điểm %)** do suy giảm tập trung vào người đi bộ (class 5), cho thấy chỉ nhìn một con số recall gộp sẽ đánh giá thấp nghiêm trọng rủi ro an toàn của bản v2. IDSW được báo riêng và tăng gần gấp đôi từ 49 lên 94.

## Quyết định: **Rework** (không phát hành v2)

Điều kiện để xem xét phát hành lại v2: (1) recall class 5 dải 10–35 m đạt tối thiểu ≥ 90% (khôi phục ngang v1); (2) chiều dài dự đoán class 3 có trung vị tỉ lệ `l_pred / l_nhãn ∈ [0,90; 1,10]`; (3) IDSW giảm về ≤ 49 và không còn lỗi hoán đổi ID giữa 2 xe song song; (4) chạy lại đánh giá sau khi sửa lệch frame `sequence_03` (f22–30) và gắn cờ vùng mù cảm biến. Chi tiết từng hạng mục xem trong `ket-qua/decision.md`.
