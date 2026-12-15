# Cắt lát — Nhóm T-006

Mỗi ô recall ghi cả tỉ lệ và tử số / mẫu số (`a/b`). Nhóm dùng cùng tập hộp nhãn cho cả v1 và v2 (BEV IoU ≥ 0,3, `lab_match >= 0`). Lát có mẫu số dưới 30 được ghi chú là ít mẫu.

## 1. Bảng cắt lát chính (gộp 5 sequence)

| Nhóm lát | Lát | Định nghĩa | Recall v1 (a/b) | Recall v2 (a/b) | Chênh lệch (v2 − v1) | Nhận xét |
| --- | --- | --- | --- | --- | ---: | --- |
| **Khoảng cách** | 0–10 m | khoảng cách BEV từ tâm hộp nhãn tới xe ego `< 10 m` | 92,3% (492/533) | 91,2% (486/533) | −1,1 điểm % | Giảm nhẹ ở cự ly rất gần. |
| | **10–20 m** | khoảng cách BEV `[10, 20) m` | **89,2% (1.044/1.171)** | **80,8% (946/1.171)** | **−8,4 điểm %** | **Suy giảm mạnh nhất theo khoảng cách** (−98 TP). |
| | **20–35 m** | khoảng cách BEV `[20, 35) m` | **84,8% (1.700/2.004)** | **78,3% (1.570/2.004)** | **−6,5 điểm %** | Suy giảm rất nặng (−130 TP); vùng 10–35 m chiếm **228/245 TP** bị mất. |
| | 35–50 m | khoảng cách BEV `[35, 50) m` | 82,4% (1.362/1.652) | 81,9% (1.353/1.652) | −0,5 điểm % | Gần như không đổi giữa v1 và v2. |
| | ≥ 50 m | khoảng cách BEV `≥ 50 m` | 74,5% (1.085/1.456) | 74,4% (1.083/1.456) | −0,1 điểm % | Recall thấp ở **cả hai bản** do điểm LiDAR thưa dần ở xa (SNS). |
| **Class nhãn** | Class 1 (Ô tô con) | `cls == 1` (trung vị 4,42×1,80×1,55 m) | 82,8% (3.808/4.597) | 82,4% (3.787/4.597) | −0,5 điểm % | Gần như giữ nguyên (−21 TP). |
| | Class 2 (Xe tải nhỏ/van) | `cls == 2` (trung vị 5,99×2,36×2,43 m) | 91,0% (202/222) | 91,0% (202/222) | 0,0 điểm % | Không đổi; không chứng minh v2 "ổn định hơn ở xe lớn". |
| | Class 3 (Xe buýt/tải lớn) | `cls == 3` (trung vị 12,00×2,90×3,23 m) | 80,6% (125/155) | 80,6% (125/155) | 0,0 điểm % | Recall không đổi nhưng **v2 co chiều dài hộp xuống trung vị 0,619× nhãn** (so với v1 là 0,998×). |
| | Class 4 (Xe máy/đạp) | `cls == 4` (trung vị 2,30×0,80×1,40 m) | 83,9% (1.107/1.320) | 82,8% (1.093/1.320) | −1,1 điểm % | Giảm nhẹ (−14 TP). |
| | **Class 5 (Người đi bộ)** | `cls == 5` (trung vị 0,80×0,80×1,70 m) | **84,5% (441/522)** | **44,3% (231/522)** | **−40,2 điểm %** | **Lát làm đảo ngược hoàn toàn kết luận**: riêng Class 5 mất **210/245 TP (85,7% toàn bộ suy giảm recall)**. |
| **Số điểm LiDAR** | **0 điểm** | `n_points == 0` (`src=label`) | **7,1% (46/649)** | **6,9% (45/649)** | −0,2 điểm % | Cực thấp ở **cả hai bản** (chủ yếu do vùng mù cảm biến SNS, nhãn ma LBL, lệch frame PRC). |
| | **< 8 điểm** | `n_points < 8` (`src=label`) | **8,2% (73/888)** | **8,0% (71/888)** | −0,2 điểm % | Cả v1 và v2 đều không phát hiện được khi thiếu điểm LiDAR (SNS). |
| | 8–24 điểm | `8 ≤ n_points < 25` | 93,0% (1.310/1.409) | 90,2% (1.271/1.409) | −2,8 điểm % | v1 rất tốt; v2 bắt đầu tụt (−39 TP). |
| | **25–99 điểm** | `25 ≤ n_points < 100` | **93,1% (1.942/2.087)** | **86,1% (1.797/2.087)** | **−6,9 điểm %** | **v2 bỏ sót nặng dù vật có rất nhiều điểm LiDAR** (−145 TP). |
| | ≥ 100 điểm | `n_points ≥ 100` | 97,0% (2.358/2.432) | 94,5% (2.299/2.432) | −2,4 điểm % | v2 vẫn bỏ sót 59 hộp cực dày điểm. |
| **Lát chéo (quyết định)** | **Class 5 & ≥ 8 điểm** | người đi bộ đủ điểm LiDAR | **94,5% (433/458)** | **49,1% (225/458)** | **−45,4 điểm %** | Bác bỏ hoàn toàn giả thuyết "do nhãn/cảm biến": vật đủ điểm, v1 đạt 94,5% nhưng v2 tụt còn 49,1%. |
| | **Class 5 & 10–20 m** | người đi bộ cự ly 10–20 m | **91,5% (108/118)** | **18,6% (22/118)** | **−72,9 điểm %** | **Lỗ hổng cực kỳ nguy hiểm của v2** (−86 TP). |
| | **Class 5 & 20–35 m** | người đi bộ cự ly 20–35 m | **90,3% (159/176)** | **19,9% (35/176)** | **−70,5 điểm %** | **Lỗ hổng cực kỳ nguy hiểm của v2** (−124 TP). Tổng `10–35 m` giải thích **210/210 (100%)** số người đi bộ bị v2 bỏ sót thêm! |
| | Class 5 & 0–10 m *(ít mẫu)* | người đi bộ `< 10 m` (`b=14 < 30`) | 92,9% (13/14) | 92,9% (13/14) | 0,0 điểm % | Ít mẫu (`n=14`), không đổi giữa v1 và v2. |
| | Class 5 & 35–50 m | người đi bộ `[35, 50) m` | 86,3% (120/139) | 86,3% (120/139) | 0,0 điểm % | Không đổi giữa v1 và v2. |
| **Vị trí & thời gian** | Đầu sequence (f0–19) | `frame ∈ [0, 19]` | 88,0% (2.427/2.758) | 83,8% (2.310/2.758) | −4,2 điểm % | Cao nhất ở cả 2 bản do chưa rơi vào các cửa sổ mất cảm biến/lệch frame giữa-cuối sequence. |
| | Giữa sequence (f20–39) | `frame ∈ [20, 39]` | 83,2% (1.808/2.174) | 79,2% (1.722/2.174) | −4,0 điểm % | Chịu ảnh hưởng lệch frame ở `sequence_03` (f22–30) và mất cảm biến ở `sequence_04` (f10–24). |
| | Cuối sequence (f40–59) | `frame ∈ [40, 59]` | 76,9% (1.448/1.884) | 74,6% (1.406/1.884) | −2,2 điểm % | Thấp ở cả 2 bản do cửa sổ mất cung góc LiDAR tập trung ở f38–54 (`sequence_01, 03, 05`). |
| | Gần khoảng đứt (±1 frame) | trong vòng ±1 frame quanh `ego == null` | 89,9% (968/1.077) | 85,7% (923/1.077) | −4,2 điểm % | Recall tổng quanh gap không thấp hơn ngoài gap, nhưng **gap dài ~13,5 s gây 100% reset ID** ở `sequence_03` f5 (3/3 track) và `sequence_05` f20 (1/1 track). |
| | Ngoài khoảng đứt (> ±2 frame) | cách mọi `gap` trên 2 frame | 82,2% (4.556/5.542) | 78,6% (4.358/5.542) | −3,6 điểm % | Khẳng định suy giảm recall −3,6 điểm % của v2 xảy ra **khắp nơi, không do gap**. |
| **Đặc thù sequence_03** | **`sequence_03` f22–30** | đoạn ngay sau gap f21 của `sequence_03` | **7,6% (9/118)** | **7,6% (9/118)** | **0,0 điểm %** | **Lỗi quy trình (PRC) lệch đúng 1 frame**: dịch nhãn sang f+1 khôi phục khớp 85%–100% (ví dụ f22 từ 2/35 lên 30/35, f24–30 lên 100%). |
| | **`sequence_03` f38–50** | cửa sổ mất cung góc LiDAR `[180°, 300°]` | **38,2% (78/204)** | **38,2% (78/204)** | **0,0 điểm %** | Lỗi cảm biến (SNS) tác động giống hệt v1 và v2. |
| | `sequence_03` các frame khác | ngoài f22–30 và f38–50 | 93,9% (782/833) | 88,6% (738/833) | −5,3 điểm % | Khi tách PRC và SNS ra, `sequence_03` có nền v1 rất cao (93,9%) và v2 giảm −5,3 điểm %. |

## 2. Phân tích theo thời gian, khoảng đứt dữ liệu và vùng mù cảm biến

1. **Lỗi đồng loạt do lệch frame quy trình (PRC) ở `sequence_03` (f22–30):**
   - Ngay sau khoảng đứt `f=21` (`dt = 2.000 ms`), từ **frame 22 đến frame 30** đồng loạt hàng chục track bị vừa `miss` vừa `fp` (`f=22` có 66 episode lỗi đồng thời; recall cả v1 và v2 rơi thẳng xuống **7,6% = 9/118**).
   - Kiểm chứng căn chỉnh với đám mây điểm LiDAR (`bev_points.json`) xác nhận: ở các frame 22–30, số điểm trung vị trong hộp nhãn `L(f)` bằng **0,0**, trong khi hộp dự đoán `P(f)` khớp tốt với LiDAR (trung vị 1,5–9,0 điểm BEV) và hộp nhãn `L(f)` khớp lại dự đoán `P(f+1)` với IoU 0,81–0,92. Đây là lỗi **lệch đồng bộ 1 frame giữa nhãn và dữ liệu LiDAR** trong pipeline.
2. **Khoảng đứt dài (`ego = null`) gây reset ID (PRC):**
   - Trong 12 khoảng đứt trên 5 sequence (`sequence_01`: không có; `02`: f28, 49, 52; `03`: f5, 21; `04`: f4, 7; `05`: f3, 20, 26, 29, 36), các khoảng đứt ngắn 1,5–2,0 s không gây đổi ID, nhưng hai khoảng đứt dài **13,5 giây** (`sequence_03` f5: `dt=13.500 ms` và `sequence_05` f20: `dt=13.499 ms`) khiến **100% track đi qua bị đổi ID giống hệt nhau ở cả v1 và v2** (`3/3` và `1/1`).
3. **Bốn cửa sổ mất cung góc LiDAR ~115°–120° kéo dài 13–15 frame (SNS):**
   - Phân tích mật độ điểm theo góc phương vị (5°/ô) trên `bev_points.json` phát hiện 4 đợt cảm biến LiDAR mất hoàn toàn điểm theo cung góc cố định (tác động giống hệt v1 và v2):
     - `sequence_01`: **f40–54** (15 frame), cung mù **[60°, 180°]**
     - `sequence_02`: **không có**
     - `sequence_03`: **f38–50** (13 frame), cung mù **[180°, 300°]**
     - `sequence_04`: **f10–24** (15 frame), cung mù **[5°, 120°]**
     - `sequence_05`: **f38–52** (15 frame), cung mù **[65°, 180°]**

## 3. Lát nào suy giảm nhiều nhất từ v1 sang v2?

- **Class 5 (Người đi bộ) trong dải 10–35 m** suy giảm thảm khốc nhất:
  - `10–20 m`: giảm **−72,9 điểm %** (`91,5% → 18,6%`, mất 86/118 hộp).
  - `20–35 m`: giảm **−70,5 điểm %** (`90,3% → 19,9%`, mất 124/176 hộp).
- So sánh từng hộp giống hệt nhau giữa v1 và v2 trên toàn bộ 6.816 hộp nhãn cho thấy: **v2 không bắt thêm được bất kỳ hộp nào so với v1 (0 hộp)**, nhưng bỏ sót thêm đúng **245 hộp**, trong đó **210 hộp (85,7%) là Class 5 ở đúng dải 10–35 m**, 21 hộp Class 1 và 14 hộp Class 4 — với **243/245 hộp (99,2%) có ≥ 8 điểm LiDAR** và **204/245 hộp (83,3%) có ≥ 25 điểm LiDAR**. Đây là lỗi mô hình v2 (MDL), hoàn toàn không phải lỗi nhãn.

## 4. Lát nào có recall thấp ở cả hai bản (khả năng không phải do mô hình)?

- **Hộp nhãn có `< 8` điểm LiDAR:** v1 = **8,2% (73/888)**, v2 = **8,0% (71/888)** (riêng 0 điểm: 7,1% vs 6,9%) — nguyên nhân chủ yếu là 4 cửa sổ mất cung góc cảm biến LiDAR (**SNS**) và một số hộp nhãn ma 0 điểm (**LBL**).
- **`sequence_03` đoạn f22–30:** v1 = **7,6% (9/118)**, v2 = **7,6% (9/118)** — nguyên nhân là lỗi lệch đồng bộ 1 frame sau khoảng đứt (**PRC**).
- **Khoảng cách `≥ 50 m`:** v1 = **74,5% (1.085/1.456)**, v2 = **74,4% (1.083/1.456)** — giới hạn tầm xa cảm biến LiDAR (**SNS**).
