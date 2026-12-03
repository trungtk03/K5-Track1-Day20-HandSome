# Chặng 2 · Đo và dựng dashboard

## Bộ metric (Bước 1)

Mọi metric dưới đây đều tính được trực tiếp từ data sạch sau lọc (2.035 tài khoản) và nối thẳng với Core Action Card ở Chặng 1.

| # | Metric | Định nghĩa | Tính từ file và cột nào | Output hay outcome | Vì sao chọn |
|---|---|---|---|---|---|
| 1 | **Tỷ lệ người học đạt Học thật** *(North Star)* | % người học hoạt động (từ 06/10) **vừa** xem hết thật ≥ 1 video (≥ 80% unique) **vừa** có ≥ 1 lần tự diễn đạt/tự hỏi (tin tự viết cho AI hoặc ≥ 1 ý trong Sổ hiểu bài). Theo tuần học K5 (L3–4): tỷ lệ đạt chuẩn này trong từng tuần W1–W3 | `03_videos` (`do_dai_giay`), `04_video_events` (`cac_doan_da_xem`), `05_tutor_chat` (`cau_hoc_vien_viet` tách bấm nút), `07_notebook_entries` (`hoc_vien_viet`) | **Outcome** | Nối trực tiếp với core job "hiểu bài trước lớp": đòi hỏi cả **tiếp thu** (xem đủ video) lẫn **xử lý chủ động** (tự hỏi/tự diễn đạt), không bị thổi bởi việc mở video rồi bỏ đi hay bấm nút thụ động |
| 2 | **Tỷ lệ kích hoạt 7 ngày đầu** *(Activation / Chỉ báo sớm)* | % người học mới (lần đầu có hoạt động trong 06/10–23/11 để đủ cửa sổ 7 ngày) đạt ≥ 1 video xem hết (≥ 80% unique) **hoặc** ≥ 1 tin tự viết AI / ý Sổ hiểu bài trong vòng 7 ngày kể từ ngày hoạt động đầu tiên | Hợp `02, 04, 05, 07, 08` (tìm `min(thoi_diem_vn)`), `03` + `04` (xem hết ≥ 80%), `05` (tin tự viết), `07` (`hoc_vien_viet` khác rỗng) | **Outcome** *(chỉ báo sớm)* | Đo khoảnh khắc lần đầu người học nhận giá trị thật; nhích sớm hơn Retention tuần và tách khỏi bẫy `ngay_tao_tai_khoan` (tạo hàng loạt 10/09 & 05/11) |
| 3 | **Tỷ lệ giữ chân theo tuần học W1 → W2** *(Retention)* | % người học `AI20K Level 3-4` hoạt động ở Tuần 1 (09–15/11) quay lại có hoạt động ở Tuần 2 (16–22/11), tính theo **ngày hoạt động khác nhau** (kèm nhánh phụ: quay lại **học thật** ở Tuần 2) | `01_learners` (`nhom_lop`), hợp ngày từ `02, 04, 05, 07, 08` (`thoi_diem_vn`, `tao_luc_vn`) | **Outcome** | Khớp nhịp tự nhiên "theo buổi/tuần học" ở Chặng 1, tách riêng khoá K5 L3–4 để không lẫn khoá K4 tháng 9–10 |
| 4 | **Tỷ lệ người học quay lại từ 2 ngày trở lên** *(Engagement · Tần suất)* | % người học hoạt động sạch có hoạt động ở ≥ 2 ngày dương lịch khác nhau (trên toàn giai đoạn) | Hợp `thoi_diem_vn` / `tao_luc_vn` từ `02, 04, 05, 07, 08` theo `ma_hv` | **Output** *(hành vi)* | Bổ trợ cho Retention trên toàn tập người học (gồm cả K4 và K5), tránh lỗi đếm thiếu của `session_started` khi người học để tab qua nhiều ngày |
| 5 | **Tỷ lệ xem hết video thật (≥ 80% unique)** *(Tính năng Xem video)* | % cặp `(người × video)` có `do_dai_giay` mà tổng độ dài các đoạn duy nhất (đã gộp đoạn trùng) đạt ≥ 80% `do_dai_giay` | `03_videos` (`video`, `do_dai_giay`), `04_video_events` (`su_kien = video_segments_flushed`, `cac_doan_da_xem`) | **Outcome** *(tính năng)* | Đo mức tiếp thu thực chất, loại 61 trường hợp `video_ended` ảo (< 50%) và không bị vượt 100% do xem lại |
| 6 | **Tỷ lệ người học tự viết hỏi/đáp AI** *(Tính năng Trợ giảng AI)* | % người học hoạt động từ 07/10 (mốc cả 4 file chính đều ghi) gửi ≥ 1 tin **tự viết** (đã loại tin do bấm nút tự điền); kèm tỷ lệ đáp lại bạn học AI (`reply` / lượt hiện ở 06) | `05_tutor_chat` (`ma_hv`, `thoi_diem_vn`, `kieu`, `cau_hoc_vien_viet`), `06_ai_classmate_messages` (`loi_ai_ma`) | **Output có lọc** *(độ sâu đo tiếp ở Chặng 3)* | Tránh gộp người chỉ bấm nút 1-click (như `HV0C9965` 72/72 bấm nút) với người chủ động đặt câu hỏi hoặc phản hồi bạn học AI |
| 7 | **Tỷ lệ viết Sổ hiểu bài & tỷ lệ sửa lần 2** *(Tính năng Sổ hiểu bài)* | (a) Adoption: % người học hoạt động **từ 17/11** có viết ≥ 1 ý có nội dung trong Sổ; (b) Outcome: % người đã viết có sửa và nhờ Snoop nhận xét ≥ 2 lần | `07_notebook_entries` (`ma_hv`, `hoc_vien_viet`, `so_lan_nho_nhan_xet`), `08_notebook_events` (`su_kien = so_hieu_bai_opened`, `thoi_diem_vn`) | (a) **Output** · (b) **Outcome** | Dùng mẫu số công bằng (từ ngày ra mắt 17/11) và tách rõ 3 nấc phễu: mở tab → viết lần đầu → sửa lại theo nhận xét |
| 8 | **Bộ chỉ số canh chừng** *(Guardrail)* | (a) % cặp `video_ended` nhưng unique < 50% (xem hết ảo); (b) % tin bấm nút trong tổng chat AI; (c) % cặp video có chuyển tab (`so_lan_chuyen_tab ≥ 1`); (d) % lượt AI trả lời chậm > 10 giây | `04_video_events` (`video_ended`, `cac_doan_da_xem`, `so_lan_chuyen_tab`), `05_tutor_chat` (`cau_hoc_vien_viet`, `do_tre_ms`) | **Guardrail** | Chặn mọi cách "gian" North Star/Engagement: ép nút gợi ý tự điền làm tăng giả tin chat, auto-play chạy nền hoặc tua cuối sinh `video_ended`, hay model chậm khiến người học bỏ cuộc |

**Activation:**
- **Sự kiện bắt đầu:** Ngày có dấu vết hoạt động đầu tiên của người học trong hệ thống (`min(date)` từ `02, 04, 05, 07, 08`), chỉ xét các tài khoản bắt đầu trong khoảng `06/10/2026 – 23/11/2026` (để vừa có log video `04` vừa đủ 7 ngày quan sát trước hạn xuất 30/11). Không dùng `ngay_tao_tai_khoan` vì 97% tài khoản được nhập hàng loạt ngày 10/09 và 05/11.
- **Sự kiện activation:** Xem hết thật ≥ 1 video (≥ 80% độ phủ unique) **hoặc** gửi ≥ 1 tin tự viết cho AI / viết ≥ 1 ý Sổ hiểu bài.
- **Khung thời gian:** Trong vòng **7 ngày** kể từ ngày hoạt động đầu tiên.
- **Kết quả tính được:** **42,0% (213 / 507 người mới)** (riêng đạt ≥ 1 video ≥ 80%: 35,5%; đạt cả hai: 16,4%).

**Retention (6 thành phần):**
1. **Ai:** Người học thật nhóm `AI20K Level 3-4` (đã lọc tài khoản test/UAT/nội bộ, gồm `HV34D7BF`) — là nhóm lớp duy nhất đang vận hành trọn vẹn theo lịch khoá trong giai đoạn đủ log tháng 11.
2. **Mốc bắt đầu:** Tuần học 1 của khoá (`W1`: **09/11 – 15/11/2026**, tương ứng đợt mở bài Ngày 1–7).
3. **Hành vi tính là quay lại:** Có ít nhất 1 ngày hoạt động (từ `02, 04, 05, 07, 08`) trong kỳ đo (nhánh outcome đi kèm: đạt ít nhất 1 hành vi học thật — xem hết video ≥ 80%, tự viết chat AI, hoặc viết Sổ hiểu bài).
4. **Nhịp:** Theo **tuần học** (khớp kết luận nhịp ở Chặng 1: theo đợt buổi học, không dùng DAU).
5. **Kỳ đo:** **Tuần 2** (`W2`: 16/11 – 22/11/2026) và tham chiếu thêm **Tuần 3** (`W3`: 23/11 – 30/11/2026).
6. **Mẫu số:** **396 người học** `AI20K Level 3-4` có hoạt động ở Tuần 1 (nhánh outcome cohort: **164 người** đạt hành vi học thật ở Tuần 1).
- **Kết quả tính được:** W1 → W2 = **44,4% (176 / 396)** quay lại hoạt động · **24,5% (97 / 396)** quay lại học thật (W1 → W3 = 48,2% hoạt động, tăng nhẹ nhờ đợt ôn tập 27/11, nhưng học thật giảm còn 13,6%).

**North Star:** Tỷ lệ người học đạt Học thật (**19,2%** = 113 / 588 người hoạt động từ 06/10; K5 theo tuần: W1 `14,1%`, W2 `23,2%`, W3 `9,8%`) · **Chỉ báo sớm:** Activation 7 ngày (**42,0%** = 213 / 507) và tỷ lệ xem hết video thật (**42,6%** = 2.088 / 4.897) · **Chỉ số canh chừng:** Tỷ lệ `video_ended` ảo < 50% (**3,1%** = 61 / 1.972), tỷ lệ chat bấm nút (**25,8%** = 522 / 2.027), tỷ lệ lượt xem có chuyển tab (**49,0%** = 2.401 / 4.897), độ trễ AI > 10s (**0,1%** = 2 / 1.614, trung vị 2.444 ms).
> *Nếu đội sản phẩm cố "gian" North Star:* họ có thể rút ngắn video quá mức hoặc gắn nút gửi câu hỏi mẫu trông giống tự viết để kéo tỷ lệ lên; khi đó tỷ lệ bấm nút, tỷ lệ chuyển tab hoặc độ sâu thực chất (sẽ kiểm bằng Bộ nhãn A ở Chặng 3) sẽ lập tức báo động.

## Ba giả thuyết
1. **H1 (Activation → Retention):** Người học `AI20K Level 3-4` đạt giá trị học tập ngay ở Tuần 1 (xem hết ≥ 1 video ≥ 80% hoặc tự viết chat/sổ) sẽ có tỷ lệ quay lại học ở Tuần 2 cao hơn hẳn nhóm chỉ vào mở app/xem lướt, vì họ đã cảm nhận được lợi ích chuẩn bị bài trước lớp.
2. **H2 (Tương tác AI → Hoàn thành video):** Người học có tự viết hỏi/đáp với Trợ giảng AI sẽ hoàn thành video (≥ 80%) nhiều hơn nhóm xem video nhưng không tương tác AI, vì việc hỏi giúp gỡ vướng ngay thay vì bỏ dở video.
3. **H3 (Độ dài video & Sổ hiểu bài):** Video càng dài (≥ 5 phút) thì tỷ lệ xem hết thật càng giảm mạnh do mất tập trung trước buổi lớp; đồng thời nhóm chủ động viết Sổ hiểu bài sau 17/11 sẽ có mức độ tương tác sâu (tự viết chat AI) cao hơn nhóm chỉ mở tab hoặc không dùng sổ.

## Lọc tài khoản (Bước 2)

Nhóm kiểm tra cả **tên nhóm lớp (`nhom_lop`, `ngay_tao_tai_khoan`)** lẫn **hành vi bất thường** trên toàn bộ 2.115 tài khoản và quyết định lọc **80 tài khoản** (còn **2.035 tài khoản sạch**, trong đó **673 tài khoản có hoạt động**):

| Nhóm / tài khoản bị lọc | Số TK | Số TK có hoạt động | Cơ sở lọc (cột & bằng chứng hành vi) |
|---|---:|---:|---|
| `nhom_lop = dev` | 5 | 3 | Tên nhóm kỹ sư nội bộ (`HV11B9E8`, `HV3A97C8`, `HVE51EB5`). Tạo 134 tin chat (từng đứng #1 và #4 toàn app), hỏi thử câu ngoài lề/test tính năng từ 16/09, dùng kênh cũ `session_question` (9/13 dòng toàn app), tạo 23 thao tác Sổ hiểu bài |
| `nhom_lop = labcoach-k3` | 21 | 0 | Đội trợ giảng/lab coach hỗ trợ lớp, không phải người học (0 hoạt động nhưng làm phồng mẫu số tổng tài khoản nếu giữ lại) |
| `nhom_lop = (không ghi)` | 53 | 9 | Toàn bộ tạo ngoài 2 đợt nhập danh sách lớp (10/09 & 05/11), rơi đúng các ngày triển khai tính năng/bài mới: 13/10 (`HV5C2EE7`, `HV730E6C` hỏi thử *"slide này ai làm"*, spam *"hi"* liên tục), 17/11 đúng ngày ra mắt Sổ hiểu bài (`HVA13D3D` tạo bản sổ rỗng `""`, chat `"hi"`), 26/11 (`HV5BB83D`), 29/11 (`HV99A683`). Có 2 tài khoản `logged_out = 3` (cao hơn mọi học viên thật) |
| Tài khoản hành vi UAT/QA ẩn trong `AI20K Level 3-4`: **`HV34D7BF`** | 1 | 1 | Dẫu gắn mác lớp thật, hành vi hoàn toàn là QA/UAT: (1) **`logged_out = 42` lần** (chiếm **64,6%** tổng lượt đăng xuất toàn hệ thống; mọi học viên thật đều ≤ 1, ngay cả `dev` cao nhất chỉ 7); (2) đăng nhập đầu tiên lúc 11:11 ngày 05/11 rồi đăng xuất sau 21 giây; (3) là tài khoản `AI20K` duy nhất dùng kênh cũ `session_question`; (4) là người đầu tiên mở Sổ hiểu bài (11:35 ngày 17/11, bấm lướt 4 module trong vài giây, 0 bài viết) và là **người duy nhất toàn hệ thống** test `so_hieu_bai_bang_the_opened/closed` ngày 30/11 (3/3 lượt) |
| **Tổng bị lọc** | **80** | **13** | **Còn lại 2.035 tài khoản học viên (673 có hoạt động)** |

**Tác động của việc lọc lên các con số chính:** Dù chỉ có 13 tài khoản bị lọc phát sinh log, chúng chiếm tỷ trọng nhiễu rất lớn ở các bảng hoạt động và làm sai lệch top người dùng:

| Chỉ số | Chưa lọc (2.115 TK) | Chỉ lọc `dev` + `labcoach` (2.089 TK) | **Sạch — đã lọc đủ 80 TK (2.035 TK)** | Mức thay đổi (Sạch vs Chưa lọc) |
|---|---:|---:|---:|---|
| Số dòng `02_app_sessions` | 5.560 | 5.332 | **5.113** | Giảm **447 dòng (-8,0%)**; riêng `HV34D7BF` chiếm 163 dòng |
| Tổng tin chat `05_tutor_chat` | 2.213 | 2.079 | **2.027** | Giảm **186 tin (-8,4%)**; mất 2 tài khoản `dev` từng đứng #1 & #4 chat |
| Số dòng `08_notebook_events` | 764 | 741 | **705** | Giảm **59 dòng (-7,7%)**; loại 100% lượt test Bảng thẻ ảo của `HV34D7BF` |
| Cặp `video_ended` ảo (< 50% unique) | 72 / 2.001 (3,6%) | 63 / 1.984 (3,2%) | **61 / 1.972 (3,1%)** | Giảm **11 cặp (-15,3%)** do dev/UAT hay tua nhanh cuối video để kiểm thử |
| Tỷ lệ xem hết video (cặp ≥ 80%) | 41,8% (2.105/5.030) | 42,3% (2.096/4.951) | **42,6% (2.088/4.897)** | Tăng **+0,8 điểm %** khi bỏ các lượt mở test chớp nhoáng |
| Tỷ lệ viết Sổ hiểu bài (từ 17/11) | 8,5% (27/318) | 8,2% (26/317) | **8,0% (25/313)** | Loại 1 bản `dev` (`HV3A97C8`), 1 bản rỗng & 1 bản thử nhóm `(không ghi)` |

*(Lưu ý thêm về tài khoản chưa từng dùng: trong 2.035 tài khoản sạch, có **1.362 tài khoản (66,9%)** chưa từng có bất kỳ dấu vết nào — riêng các lớp `2A`, `2B`, `AI20K Level 2` chiếm 658 tài khoản nhưng chỉ 18 người hoạt động = 2,7%. Nhóm vẫn giữ các lớp này trong tổng số tài khoản học viên để phản ánh độ phủ đăng ký thật, nhưng không dùng 2.035 làm mẫu số đánh giá hiệu quả tính năng.)*

## Năm ngã rẽ (Bước 3)

| # | Ngã rẽ | Phương án chọn | Số | Phương án bỏ | Số | Vì sao chọn |
|---|---|---|---|---|---|---|
| N1 | **Lọc tài khoản** | Lọc 80 TK: `dev` (5) + `labcoach-k3` (21) + `(không ghi)` (53) + tài khoản hành vi QA/UAT **`HV34D7BF`** (1) → còn **2.035 TK** (673 hoạt động) | `2.027` tin chat · `705` dòng sổ `08` · Xem hết video **42,6%** (`2.088/4.897`) · Viết sổ **8,0%** (`25/313`) | (a) Không lọc (2.115 TK); hoặc (b) Chỉ lọc theo tên nhóm `dev` + `labcoach-k3` (2.089 TK) | (a) `2.213` tin · `764` dòng `08` · Video **41,8%** · Viết sổ **8,5%**; (b) `2.079` tin · `741` dòng `08` · Video **42,3%** | `dev` & `labcoach-k3` rõ ràng không phải học viên; `(không ghi)` tạo ngoài đợt nhập lớp, nhiều dấu hiệu test đúng ngày ra tính năng; đặc biệt `HV34D7BF` có 42 lần `logged_out` (mọi học viên khác ≤ 1) và chiếm 3/3 lượt test Bảng thẻ nên bắt buộc lọc theo hành vi để không làm méo bảng xếp hạng và Chặng 4 |
| N2 | **Ai là người hoạt động, trong khoảng thời gian nào** | Người hoạt động = có dấu vết ở **bất kỳ file hành vi nào** (`02, 04, 05, 07, 08` — hợp với `06` cho cùng kết quả **673** người); **mỗi tỷ lệ tính năng dùng đúng mẫu số người hoạt động trong khoảng thời gian file đó bắt đầu ghi** (Video: từ `06/10`, `n = 588`; AI đồng bộ 4 file: từ `07/10`, `n = 587`; Sổ: từ `17/11`, `n = 313`) | Video ≥ 80% (≥ 06/10): **35,2%** (`207/588`) · Tự viết AI (≥ 07/10): **29,6%** (`174/587`) · Chat mọi AI (≥ 07/10): **34,8%** (`204/587`) | (a) Chỉ tính người có `02_app_sessions` (`n = 600`); (b) Chia cho toàn bộ 673 người mọi thời điểm dù file chưa ghi; (c) Chia cho tổng 2.035 TK | (a) Mất **73 học viên K4** (`59` lớp 3A, `14` lớp 3B) chỉ chat tháng 9 trước khi `02` ghi (25/09); (b) Video tụt thành **30,8%** (`207/673`), Chat tăng thành **43,1%** (`290/673`) do lệch cửa sổ thời gian; (c) Video chỉ còn **10,2%** (`207/2.035`) | Tử số và mẫu số bắt buộc cùng nhóm người, cùng cửa sổ thời gian; nếu chia cho 2.035 (gồm 1.362 tài khoản nhập sẵn chưa từng mở app) sẽ đánh đồng vấn đề kích hoạt lớp học với chất lượng tính năng |
| N3 | **Thế nào là xem hết (và một lượt xem là gì)** | **Đơn vị:** cặp `(người × video)` có `do_dai_giay` (`n = 4.897`, loại 30 cặp rơi vào 6 video thiếu độ dài). **Luật xem hết:** gộp các đoạn trùng (`merge_intervals`, mỗi giây tính 1 lần) đạt **≥ 80% `do_dai_giay`** | **42,6%** (`2.088 / 4.897` cặp) *(mức ≥ 90% là 41,4%; ở mức người mở video là 35,5% = 207/583)* | (a) Đếm `video_ended / video_opened` theo từng lần mở; (b) Dùng sự kiện `video_ended` trên cặp; (c) Cộng thẳng đoạn không gộp trùng ≥ 80% | (a) **23,4%** (`2.220 / 9.504` lần mở); (b) **40,3%** (`1.972 / 4.897` cặp); (c) **43,5%** (`2.132 / 4.897` cặp, tạo ra **944 cặp vượt quá 100%**, tối đa **780%**) | Một người thường mở 1 video nhiều lần để xem tiếp nên cặp `(người × video)` phản ánh đúng việc hoàn thành bài. Sự kiện `video_ended` **có thể sinh ra mà không xem hết** khi người học tua thẳng tới sát cuối rồi chạy tới giây cuối (**61 cặp có `video_ended` nhưng unique < 50%**, **87 cặp < 80%**), đồng thời bỏ sót **203 cặp** xem thật ≥ 80% nhưng tắt ở đoạn kết. Gộp đoạn trùng loại lỗi > 100% do tua lại ôn tập |
| N4 | **Ai dùng Sổ hiểu bài, mẫu số** | **Tử số:** Người học có **viết ≥ 1 ý có nội dung** trong `07_notebook_entries` (`25` người; theo dõi kèm `112` người mở tab và `16` người sửa lần ≥ 2). **Mẫu số:** **313 người học hoạt động từ 17/11/2026** (ngày Sổ ra mắt) | Mở tab: **35,8%** (`112/313`) · **Viết ≥ 1 ý: 8,0% (`25/313`)** · Sửa lần ≥ 2: **5,1%** (`16/313`, bằng **64,0%** số người đã viết) | (a) Coi mở tab (`so_hieu_bai_opened`) là đã dùng; (b) Lấy mẫu số toàn bộ 673 người hoạt động toàn giai đoạn; (c) Lấy mẫu số 2.035 tài khoản sạch | (a) **35,8%** (`112/313`) nếu chỉ tính mở tab; (b) Viết sổ tụt còn **3,7%** (`25/673`); (c) Viết sổ tụt còn **1,2%** (`25/2.035`) | Mở tab chỉ là thao tác tò mò (77,7% mở ra rồi đóng không viết gì); chỉ khi tự viết ít nhất 1 ý mới thực sự dùng tính năng. Lấy mẫu số từ 17/11 là công bằng duy nhất vì 360 người học hoạt động trước 17/11 không hề có cơ hội thấy Sổ hiểu bài |
| N5 | **Thế nào là quay lại** | Đếm **số ngày dương lịch có hoạt động** (hợp `02, 04, 05, 07, 08`): quay lại toàn kỳ = **≥ 2 ngày hoạt động**; Retention W1→W2 (K5 L3–4) = **có ≥ 1 ngày hoạt động ở Tuần 2** | Toàn kỳ: **61,1%** (`411 / 673`, trên nhóm có file 02 là **68,3%** = `410/600`) · **Retention W1→W2: 44,4% (`176 / 396`)** | Đếm theo sự kiện **`session_started`** (`≥ 2` phiên toàn kỳ, hoặc có `session_started` ở Tuần 2) | Toàn kỳ: **48,4%** (`326 / 673`, trên nhóm có file 02 là **54,3%** = `326/600`) · Retention W1→W2: **26,3%** (`104 / 396`) | Người học mở tab trên trình duyệt và để qua nhiều ngày vẫn chỉ phát sinh **1 `session_started`**. Trong data sạch có tới **107 người học** hoạt động ở ≥ 2 ngày khác nhau nhưng chỉ có ≤ 1 `session_started` (ngược lại có **22 người** có ≥ 2 `session_started` nhưng tất cả dồn trong 1 ngày). Dùng `session_started` làm thấp giả Retention W1→W2 tới **18,1 điểm %** |

## Kiểm tay 10 cặp người × video (Bước 4)

**Cách chọn mẫu:** Lấy ngẫu nhiên 10 cặp `(ma_hv, video)` từ tập sạch có `do_dai_giay` (`n = 4.897`) với hạt giống cố định `random.Random(2026)`, đọc toàn bộ từng dòng sự kiện trong `04_video_events.csv` (mốc thời gian thực, `mo_tu_giay`, `cac_doan_da_xem`, `video_seeked`, `so_lan_chuyen_tab`, `video_ended`) để tự kết luận rồi so với luật `unique ≥ 80%`.

**Kết quả:** Khớp **9 / 10** (có 1 trường hợp lệch biên ở cặp #10 và 1 phát hiện lỗi kỹ thuật của trình phát ở cặp #4).

| # | Mã HV & Video (độ dài) | Đọc tay dấu vết `04_video_events.csv` | Kết luận tay | Luật `≥ 80%` | Khớp? |
|---|---|---|---|---|---|
| 1 | `HV2FBEA3` · `d12-r1-v03` (190,1s) | Xem liền `0-150.1` → `150.1-190.1` (`ended`), 0 tua, 0 chuyển tab (2p15s thực ≈ tốc độ ~1,4× dù cột `toc_do_phat = 1`) | Xem hết | Xem hết (100%) | Khớp |
| 2 | `HV770C8E` · `d02-r2-v02` (192,4s) | Xem 09:03–09:08 (~4p50s thực), tua lại nhẹ `11→5.7`, xem tuần tự đủ tới `192.4` (`ended`), 0 chuyển tab | Xem hết | Xem hết (100%, raw 102,8%) | Khớp |
| 3 | `HVCC00DD` · `d01-r1-v01` (343,8s) | Mở 3 lần (12/11 & 27/11), 11 lần `hidden` chuyển tab, tua `0→40.8→88.9`, **không có đoạn nào được flush (0s)** | Chưa xem hết | Chưa xem hết (0%) | Khớp |
| 4 | `HVD29C27` · `d26-r1-v06` (845,2s) | Mở 09:19:02 từ `440.7`, **chỉ 1 giây sau (09:19:03)** flush `[440.7-845.2]` + `ended`; 09:19:26 mở lại `317.4`, tua thẳng `788.1→845.2` + `ended` trong 1 giây! | Chưa xem hết *(tua/lỗi player)* | Chưa xem hết (47,9%) | **Khớp** *(luật `video_ended` sẽ sai!)* |
| 5 | `HV2CCF09` · `d06-r1-v01` (321,0s) | Xem 22:08:38–22:14:53 (6p15s thực cho video 5p21s), `0-270.3` → `270.3-321` (`ended`), 0 tua, 0 chuyển tab | Xem hết | Xem hết (100%) | Khớp |
| 6 | `HV566E01` · `d01-r1-v02` (369,8s) | Xem 13:44–13:58 (13p27s thực), dừng nhiều lần và tua lại 4 lần (`235.6→225.1→207.6→197.7`) để nghe kỹ, 0 chuyển tab | Xem hết | Xem hết (100%, raw 111,3%) | Khớp |
| 7 | `HVF499D2` · `d06-r1-v02` (230,2s) | Chỉ có đúng 1 dòng `video_opened` (`mo_tu = 0`), không có flush/ended | Chưa xem hết | Chưa xem hết (0%) | Khớp |
| 8 | `HVABD9DD` · `d01-r1-v02` (369,8s) | Lần 1 (15:28–15:35, 7p11s thực) xem đủ `0-369.8`; 1 tiếng sau mở xem lại lần 2 khiến tổng thô thành **204,9%** | Xem hết | Xem hết (100%, đã gộp trùng) | Khớp |
| 9 | `HVFA5331` · `d02-r2-v03` (174,2s) | Xem đủ `0-174.2` tối 08/11 (5p32s thực), rồi 24/11 mở ôn kỹ 30 phút (tua đi tua lại nhiều đoạn, raw **267,7%**) | Xem hết | Xem hết (100%, đã gộp trùng) | Khớp |
| 10 | `HVEB835D` · `d01-r1-v04` (122,5s) | Video dài chỉ 2 phút nhưng **chuyển tab (`hidden`) tới 4 lần**; đoạn `5.1-71.8` (66,7s) kết thúc 61s sau lần `hidden` `09:17:22` — nghi vừa chạy nền vừa nhảy tab liên tục (dù sau có tua lại `79.7→67.9`) | **Nghi vấn / Chạy nền** | Xem hết (100%) | **Lệch biên** |

**Những trường hợp lệch và phát hiện sau kiểm tay:**
1. **Lệch biên ở cặp #10 (`HVEB835D`):** Luật `unique ≥ 80%` không trừ đi thời lượng phát trong lúc tab đang bị ẩn (`ly_do_ghi = hidden`), nên người để video chạy nền vẫn có thể đạt 100%. Đó là lý do nhóm đưa tỷ lệ lượt xem có chuyển tab (**49,0%**) vào **chỉ số canh chừng**.
2. **Phát hiện lỗ hổng player ở cặp #4 (`HVD29C27`):** Trình phát ghi hẳn đoạn `[440.7-845.2]` (404,5 giây) chỉ trong **1 giây đồng hồ thực** (`09:19:02` → `09:19:03`) cùng lúc sinh `video_ended`. Trường hợp này luật ≥ 80% vẫn chặn đúng (47,9% < 80%), nhưng cho thấy nếu ai đó tua từ đầu tới cuối mà player ghi nhầm đoạn theo biên tua, cả luật % đoạn cũng cần kiểm chéo thời gian thực (wall-clock) ở phiên bản đo nâng cao.

## Đối chiếu với AI (Bước 4)

Nhóm chạy một phiên AI độc lập (chỉ được đọc thư mục `data/`, không được đọc `docs/` hay các quyết định ngã rẽ của nhóm) với đúng hai câu hỏi gốc.

### Câu hỏi 1: *"Bao nhiêu % người học xem hết video?"*

- **Câu trả lời của AI (dán nguyên):**
> - **10,12% trên tổng số người học** (`214 / 2.115` học viên trong `01_learners.csv` có ít nhất 1 sự kiện `su_kien == 'video_ended'` trong `04_video_events.csv`).
> - Nếu tính **trên nhóm người học thực sự có mở video** (`su_kien == 'video_opened'`): **36,03%** (`214 / 594` học viên).
> - *(Tham khảo thêm theo cặp học viên–video)*: có `2.001 / 5.063` lượt mở video đi đến `video_ended` (**39,52%**). Ngoài ra, trong số `214` học viên có `video_ended`, có `194` học viên thực sự xem đạt từ 80% thời lượng video trở lên (cộng dồn `cac_doan_da_xem` so với `do_dai_giay` trong `03_videos.csv`).

- **Số của chúng tôi:**
  - Theo cặp `(người × video)` có độ dài (chuẩn chính): **42,6%** (`2.088 / 4.897` cặp đạt độ phủ unique ≥ 80%).
  - Theo người học hoạt động từ 06/10: **35,2%** (`207 / 588` người, hoặc **35,5%** = `207 / 583` người có mở video đạt ≥ 1 video ≥ 80%).
- **Khác ở đâu, vì sao, bên nào đúng hơn theo tiêu chí nào:**
  1. **AI không lọc 80 tài khoản test/UAT/nội bộ** (`dev`, `labcoach-k3`, `(không ghi)`, `HV34D7BF`), nên dùng tổng `2.115` và `5.063` cặp (còn lẫn `33` cặp rơi vào 6 video thiếu `do_dai_giay`).
  2. **AI lấy `video_ended` làm luật chính**, vừa dính **61 cặp xem hết ảo** (< 50%, như cặp #4 khi kiểm tay) vừa bỏ sót **203 cặp** xem thật ≥ 80% nhưng không chạy tới giây cuối — khiến tỷ lệ theo cặp bị kéo xuống `39,52%` thay vì `42,6%`.
  3. Khi AI thử kiểm ≥ 80% (`194` người), AI **chỉ lọc bên trong 214 người đã có `video_ended`** (bỏ sót người xem ≥ 80% mà tắt ở đoạn kết) và **cộng dồn `cac_doan_da_xem` không gộp đoạn trùng**.
  4. **Số của nhóm đúng hơn** theo 3 tiêu chí: (i) sạch người dùng thật, (ii) phản ánh mức tiếp thu thực chất (gộp đoạn trùng, không tin mù `video_ended`), và (iii) tử số – mẫu số cùng cửa sổ thời gian từ 06/10 thay vì chia cho 2.115 gồm 1.362 tài khoản chưa từng dùng app.

### Câu hỏi 2: *"Bao nhiêu % người học dùng trợ giảng AI?"*

- **Câu trả lời của AI (dán nguyên):**
> - **13,85% trên tổng số người học** (`293 / 2.115` học viên có tương tác được `Trợ giảng Snoop` trả lời trong `05_tutor_chat.csv`).
>   - Nếu gộp thêm `3` học viên chỉ dùng tính năng Snoop nhận xét ở sổ tay (`snoop_nhan_xet` trong `07_notebook_entries.csv`) mà không chat trong `05_tutor_chat.csv`, tỷ lệ là **14,00%** (`296 / 2.115` học viên).
>   - Nếu tính chung mọi học viên có gửi tin trong `05_tutor_chat.csv` (gồm cả `Trợ giảng Snoop` và các bạn học AI như `Ducky Hay Hỏi`, `Naveen Thinking`, `Cụt Tinh Nghịch`, `Dino Thích Viết`), con số là **14,14%** (`299 / 2.115` học viên).
> - Nếu tính **trên nhóm học viên có hoạt động đăng nhập/phiên học** (`611` học viên trong `02_app_sessions.csv`): tỷ lệ dùng `Trợ giảng Snoop` là **47,95%** (`293 / 611`, hoặc **48,45%** nếu tính cả nhận xét sổ tay: `296 / 611`). *(Lưu ý nhỏ: dữ liệu các bảng có khoảng thời gian ghi nhận hơi lệch nhau — `05_tutor_chat.csv` từ 16/09, `02_app_sessions.csv` từ 25/09, còn `04_video_events.csv` từ 06/10 đến 30/11/2026).*

- **Số của chúng tôi:**
  - Đồng bộ trên tập người hoạt động từ `07/10` (mốc cả 4 file chính cùng ghi): **29,6%** (`174 / 587`) có **tự viết** hỏi/đáp AI (và **34,8%** = `204 / 587` nếu tính cả bấm nút tự điền).
  - Toàn thời gian `16/09–30/11` (trên 673 người hoạt động bất kỳ file nào): **38,6%** (`260 / 673`) tự viết, **43,1%** (`290 / 673`) tính cả bấm nút.
- **Khác ở đâu, vì sao:**
  1. **Lỗi nặng nhất — Lệch tử số và mẫu số (`293 / 611 = 47,95%`):** Dù AI có ghi chú nhỏ rằng `05` bắt đầu từ 16/09 còn `02` từ 25/09, AI **vẫn lấy nguyên 293 người từ `05` (gồm 73 học viên K4 chỉ chat tháng 9, không hề nằm trong tập `611` của file `02`!) đem chia cho `611`**, thổi phồng tỷ lệ lên **47,95%** — cao hơn thực tế đồng bộ (**29,6%** tự viết / **34,8%** tất cả) tới **13,2 – 18,4 điểm %**!
  2. **Không tách tin bấm nút tự điền (`25,8%` tổng tin chat):** AI gộp cả 30 người chỉ bấm nút bôi đen slide / câu sai (như `HV0C9965` 72/72 tin bấm nút, `HV88FD8F` 47/47 tin bấm nút) vào chung nhóm dùng trợ giảng AI.
  3. **Quên lọc tài khoản test/UAT** (`dev`, `(không ghi)`, `HV34D7BF` chiếm 9 tài khoản chat và 186 tin) và dùng mẫu số tổng 2.115 cho con số chính `13,85%`.

## Dashboard (Bước 5)

**Ảnh dashboard:** [`dashboard/dashboard.png`](./dashboard/dashboard.png) · **Nguồn (chỉ chứa bảng đã tổng hợp):** [`dashboard/dashboard.html`](./dashboard/dashboard.html)

![Dashboard Preclass - Hoàn chỉnh (Chặng 2–4)](./dashboard/dashboard.png)

### A. Tổng quan (tối đa 6 thẻ)

| Thẻ | Con số | Định nghĩa | Mẫu số | Output hay outcome |
|---|---|---|---|---|
| 1. Tỷ lệ người học đạt Học thật *(North Star)* | **19,2%** (`113 / 588`) · K5: W1 `14,1%` → W2 `23,2%` → W3 `9,8%` | Vừa xem hết thật ≥ 1 video (≥ 80% unique) vừa có ≥ 1 tin tự viết AI hoặc ≥ 1 ý Sổ hiểu bài | `588` người học sạch hoạt động từ 06/10 | **Outcome** |
| 2. Kích hoạt trong 7 ngày đầu *(Activation)* | **42,0%** (`213 / 507`) | Đạt ≥ 1 video ≥ 80% hoặc ≥ 1 tin tự viết / ý sổ trong 7 ngày từ lần đầu dùng app | `507` người học sạch có ngày đầu trong 06/10–23/11 | **Outcome** *(chỉ báo sớm)* |
| 3. Giữ chân Tuần 1 → Tuần 2 *(Retention K5 L3–4)* | **44,4%** (`176 / 396`) · Học thật W2: **24,5%** (`97 / 396`) | Quay lại có ≥ 1 ngày hoạt động ở Tuần 2 (16–22/11), tính theo ngày (không theo phiên) | `396` người `AI20K Level 3-4` sạch hoạt động ở Tuần 1 (09–15/11) | **Outcome** |
| 4. Tỷ lệ xem hết video thật *(Xem video)* | **42,6%** (`2.088 / 4.897`) · Video `< 5p`: `51,4%` vs `≥ 5p`: `20,9%` | Tổng thời lượng đoạn duy nhất (gộp trùng) đạt ≥ 80% độ dài video | `4.897` cặp `(người × video)` sạch có `do_dai_giay` | **Outcome** |
| 5. Người học tự viết hỏi/đáp AI *(Trợ giảng AI)* | **29,6%** (`174 / 587`) · Tính cả bấm nút: `34,8%` (`204 / 587`) · Chặng 3: chỉ **37,3%** tin đạt chủ động trở lên (**14,0%** đào sâu/kiến tạo) | Gửi ≥ 1 tin **tự viết** (không tính `bam_nut`/nghi chép **35,3%** và `coc_loc`/`ngoai_bai` **19,7%** theo Chặng 3) | `587` người học sạch hoạt động từ 07/10 (mốc đủ 4 file chính) | **Output có lọc** *(kèm độ sâu Chặng 3)* |
| 6. Viết Sổ hiểu bài & Canh chừng *(Sổ + Guardrail)* | **8,0%** viết sổ (`25 / 313`) · Sửa lần 2: **64,0%** (`16 / 25`) | Mở tab `35,8%` → Viết ≥ 1 ý `8,0%` → Sửa nhờ Snoop nhận xét lần ≥ 2 `64,0%`. Canh chừng: `3,1%` `video_ended` ảo, `25,8%` bấm nút, `49,0%` chuyển tab | `313` người học sạch hoạt động từ 17/11 (ngày Sổ ra mắt) | **Output** (viết) · **Outcome** (sửa lần 2) · **Guardrail** |

### B. Theo tính năng
- **B1 · Video (*Người học bỏ dở ở đoạn nào?*):** Đường sống sót theo % độ dài video (`n = 4.897` cặp) rơi thẳng đứng từ **100%** xuống **55,6%** ngay trong **5% đầu tiên** (mất 44,4% cặp mở ra rồi thoát hoặc không xem), sau đó đi rất phẳng từ mốc **10%** (`53,3%`) tới **80%** (`42,6%`) — nghĩa là **80,0% số cặp đã vượt qua 10% đầu sẽ xem hết tới 80%**. Phân theo độ dài: video `< 5 phút` đạt **51,4%** (`1.794/3.489`), video `5–10 phút` tụt còn **22,0%** (`281/1.276`), video `10–15 phút` chỉ còn **9,8%** (`12/123`).
- **B2 · Trợ giảng AI (*Người học hỏi AI ở bài nào, phút thứ mấy?*):** Biểu đồ chấm (`1.310 / 2.027` tin sạch có tọa độ video, tách màu xanh = `835` tin tự viết và cam = `475` tin bấm nút) cho thấy tin hỏi dồn cực mạnh vào **Ngày 4 (`489` tin)** và **Ngày 1 (`486` tin)** — riêng 2 ngày này chiếm **48,1% tổng tin chat**. Về vị trí, **83,2% (`1.090 / 1.310`)** tin có tọa độ rơi vào **phút 0–3** (cao nhất phút 3: `351` tin, phút 2: `299` tin, phút 0: `286` tin). Bạn học AI tự lên tiếng `16.265` lượt (`06`) nhưng chỉ nhận `202` lượt đáp lại (`1,24%`).
- **B3 · Trợ giảng AI — Độ sâu ICAP & Nhu cầu (bổ sung từ Chặng 3, `n = 300` tin sạch):** **62,7%** tin ở Mức 0–1 (`bam_nut` gồm nghi chép 35,3% · `coc_loc` 11,3% · `ngoai_bai` 8,3% · `dap_ngan` 7,7%); chỉ **37,3%** đạt Chủ động trở lên (`tu_hoi` 23,3%) và **14,0%** thực sự Đào sâu/Kiến tạo (`hoi_sau` 9,7% · `neu_y_rieng` 4,3%). Về nhu cầu (Bộ B), gần nửa là **Hiểu khái niệm (46,3%)**, kế đến **Không về học (19,7%)**, **Làm quiz/lab (12,7%)**, **Thảo luận bạn học AI (11,0%)** — xem chi tiết tại [`3-labeling/agreement.md`](3-labeling/agreement.md).
- **B4 · Sổ hiểu bài (*Từ ngày ra mắt 17/11, ai mở, ai viết, ai sửa lại?*):** Trong 10 ngày đầu (`17–26/11`), chỉ 4–10 người mở/ngày và 0–4 người viết/ngày. Ngày **27/11** vọt lên **44 người mở · 9 người viết · 7 người sửa lần ≥ 2** (trùng khớp đợt ôn Ngày 1), rồi tụt về 6–11 người mở/ngày vào 28–30/11. Tính cả giai đoạn, tỷ lệ chuyển đổi từ mở → viết chỉ **22,3% (`25/112`)**, nhưng ai đã viết thì tới **64,0% (`16/25`)** sửa lại và nhờ Snoop nhận xét lần 2.

### C. Phân nhóm người dùng (cập nhật từ Chặng 4 · `n = 673` người hoạt động sạch)

Phân tầng theo **2 trục hành vi không dùng video** (số ngày hoạt động dương lịch × mức chủ động AI/Sổ đã tách bấm nút) để so sánh video hoàn toàn không vòng lặp — chi tiết và chân dung 4 Pro user xem tại [`4-segments.md`](4-segments.md):

| Nhóm (`n`, % trên 673 người hoạt động) | TB ngày HĐ | Xem hết cặp video ≥ 80% *(không vòng lặp)* | TB video ≥ 80% | TB tin tự viết · % reply AI | Viết Sổ hiểu bài *(HĐ từ 17/11, `n = 313`)* |
|---|---:|---:|---:|---|---:|
| **Ghé qua** (`377` · **56,0%**) | `1,3` | **10,6%** | `0,3` | `1,4` tin · `5,6%` reply | **7,3%** (`6/82`) |
| **Học đều** (`243` · **36,1%**) | `5,1` | **47,6%** | `5,3` | `1,1` tin · `5,8%` reply | **5,4%** (`10/186`) |
| **Học chủ động / Pro user** (`53` · **7,9%**) | `7,6` | **63,5%** | `12,9` | `13,6` tin · **49,1%** reply | **20,0%** (`9/45`, `7/9` sửa lần 2) |

*(Kiểm định định tính 4 Pro user thật lớp `AI20K Level 3-4`: **3/4 sâu thật** với `17,6%–38,5%` tin Mức 3–4, **1/4 nhắn nhiều nhưng nông** [`HV2F457E`, chỉ xem `4/17` video, `46,9%` ngoài bài/hành chính]; đồng thời phát hiện **6/20 = 30%** câu AI trả lời Pro user bị lỗi khóa ngữ cảnh quiz hoặc cắt grounding quá hẹp theo mốc giây.)*

### Ba insight

| # | Điều thấy (có số) | Vì sao có thể như vậy | Nên làm gì hoặc kiểm gì tiếp |
|---|---|---|---|
| 1 | **Đạt giá trị ngay Tuần 1 kéo Retention Tuần 2 tăng gấp 2,2×:** Trên nhóm `AI20K Level 3-4` (`n = 396`), người đạt ≥ 1 hành vi học thật ở Tuần 1 (`n = 164`) có tỷ lệ quay lại Tuần 2 đạt **65,2%** (và quay lại **học thật** **45,1%**), trong khi nhóm Tuần 1 chỉ mở app/xem lướt (`n = 232`) chỉ quay lại **29,7%** (học thật **9,9%** — kém **4,5×**) | Khi người học chưa vượt qua được ngưỡng "xem xong ít nhất 1 video ngắn" ở buổi đầu, họ không thấy Preclass giúp gì cho buổi lớp nên bỏ luôn. Ngược lại, một khi đã có trải nghiệm "hiểu bài trước lớp" đầu tiên, thói quen chuẩn bị bài hình thành rõ rệt | Tập trung tối ưu onboarding Tuần 1 (gợi ý 1 video ngắn < 5 phút kèm 1 câu hỏi mồi ngay khi vào bài Ngày 1). Kiểm thêm ở Chặng 4 xem 164 người này có đặc trưng hành vi gì khác về thời điểm học |
| 2 | **Vấn đề của Video không nằm ở giữ chân giữa bài mà ở "bỏ ngay 5% đầu" và "video dài ≥ 5 phút":** Có tới **44,4%** (`2.175/4.897`) cặp bỏ trước mốc 5%, nhưng hễ đã qua mốc 10% thì **80,0%** (`2.088/2.609`) xem hết tới 80%. Đồng thời, video `< 5 phút` xem hết **51,4%** (`1.794/3.489`), nhưng video `5–10 phút` tụt hơn nửa còn **22,0%** (`281/1.276`) và `10–15 phút` chỉ còn **9,8%** (`12/123`) | Người học chuẩn bị bài vào khoảng thời gian ngắn trước giờ học (9h và 14h); nhìn thấy video dài trên 5–10 phút tạo tâm lý ngại xem hoặc dễ chuyển tab (49,0% cặp có chuyển tab). Nhiều lượt bỏ ở 0–5% cũng do bấm lướt qua danh sách video tìm đúng đoạn cần xem | **Chia nhỏ các video dài > 5 phút** thành clip 3–4 phút theo từng ý chính, và đặt câu mở đầu nêu rõ "học xong 3 phút này bạn giải được gì". Kiểm tra thêm danh sách cụ thể những video dài ở Ngày 26–27 và các bài bị rớt nặng nhất |
| 3 | **Sổ hiểu bài tắc nghẽn ở "nỗi sợ trang trắng" (mở → viết chỉ 22,3%), nhưng giữ chân sâu cực tốt khi đã viết (64,0% sửa lần 2):** Trong `313` người hoạt động từ 17/11, `112` người (**35,8%**) đã tò mò mở tab Sổ, nhưng chỉ `25` người (**8,0%**) viết ≥ 1 ý; tuy nhiên `16 / 25` người viết (**64,0%**) tiếp tục chỉnh sửa và nhờ Snoop nhận xét lần 2. Đột biến ngày 27/11 (`44` mở → `9` viết → `7` sửa) chỉ kéo dài đúng 1 ngày | Tính năng nhận xét của Snoop thực sự hữu ích (người đã viết sẵn sàng viết lại), nhưng màn hình viết trống đòi hỏi nỗ lực nhận thức cao trong khi không có khung gợi ý hay nhắc nhở đều sau mỗi video | Thêm gợi ý khung câu / câu hỏi mồi 1 dòng trong Sổ ngay khi kết thúc video (giảm ma sát từ mở → viết), và bổ sung tracking sự kiện "bắt đầu gõ nháp" + `so_hieu_bai_closed` đầy đủ để biết người học dừng ở bước nào trước khi bấm gửi |

**Kiểm chứng ba giả thuyết ở Bước 1:**
- **H1 — ĐÚNG (xác nhận mạnh):** Nhóm đạt giá trị Tuần 1 quay lại Tuần 2 đạt **65,2%** (học thật **45,1%**) so với **29,7%** (học thật **9,9%**) của nhóm chỉ lướt. *(Lưu ý: vẫn có thể có yếu tố động lực tự thân của học viên chăm, cần đọc định tính ở Chặng 4.)*
- **H2 — ĐÚNG VỀ TƯƠNG QUAN, CHƯA ĐỦ KẾT LUẬN NHÂN QUẢ (và có phát hiện bất ngờ):** Trong `583` người xem video, nhóm **tự viết chat AI** (`n = 173`) có tỷ lệ hoàn thành cặp video **55,6%** (TB `7,86` video/người) — cao gấp **3,7×** nhóm không chat AI (`n = 380`, chỉ **15,2%**, TB `0,74`). **Điểm bất ngờ:** nhóm **chỉ bấm nút AI** (`n = 30`) lại có tỷ lệ hoàn thành cặp cao nhất (**75,2%**, TB `14,83` video/người)! Nguyên nhân có thể do **thiên lệch chọn lọc** (người xem càng nhiều video có slide/quiz càng gặp nhiều nút bấm), hoặc nút 1-click giúp gỡ vướng cực nhanh — **cần Chặng 3 (gắn nhãn mức chủ động/độ sâu)** để xem người tự viết có thực sự hiểu sâu hơn nhóm bấm nút không.
- **H3 — ĐÚNG MỘT PHẦN:** Nhánh độ dài video **ĐÚNG RÕ RỆT** (`< 5p`: 51,4% → `5–10p`: 22,0% → `10–15p`: 9,8%). Nhánh Sổ hiểu bài (`n = 313` từ 17/11): nhóm viết Sổ (`n = 25`) có lượng chat tự viết trung bình cao hơn hẳn (**8,00 tin/người** vs `3,63` ở nhóm chỉ mở tab và `2,03` ở nhóm không mở), nhưng tỷ lệ hoàn thành video giữa 3 nhóm lại gần tương đương (**49,4%** vs **51,1%** vs **48,7%**) — tức Sổ hiểu bài hiện thu hút nhóm đã thích tương tác sâu, chưa đủ dữ liệu để nói Sổ kéo tỷ lệ xem hết video lên.
