# Chặng 1 · Hiểu sản phẩm
## Bản đồ dấu vết (Bước 1)

| Bước bạn làm | File và sự kiện | Cột quan trọng | Dấu vết này nói được gì, không nói được gì |
|---|---|---|---|
| 0. Đăng nhập, vào Lớp học AI | `02_app_sessions` · `logged_in`, `session_started`, `view_opened` (`man_hinh = classroom`) | `thoi_diem_vn`, `thiet_bi`, `man_hinh` | **Nói được:** có vào app, lúc nào, bằng thiết bị gì, mở màn nào. **Không nói được:** vào để học hay chỉ lướt qua. Mở app một lần rồi để tab cả tuần vẫn chỉ là **1 phiên**, nên đếm số phiên sẽ thấp hơn thực tế |
| 1. Xem video ≥ 3 phút | `04_video_events` · `video_opened` → nhiều dòng `video_segments_flushed` → (có thể) `video_ended` | `mo_tu_giay`, `cac_doan_da_xem`, `ly_do_ghi`, `so_lan_chuyen_tab`, `toc_do_phat` | **Nói được:** đã phát những đoạn nào, dừng hay chuyển tab bao nhiêu lần. **Không nói được:** người học có đang nhìn màn hình không. Video chạy ở tab khác vẫn được ghi là "đã phát". **Dấu vết có thể nói sai:** `video_ended` chỉ có nghĩa là video chạy tới giây cuối, tua tới cuối cũng sinh ra sự kiện này. Trong data, **72 trên 2.001** cặp người × video có `video_ended` nhưng phần thật sự đã phát dưới 50% độ dài video. Xem lại một đoạn thì đoạn đó bị ghi nhiều lần, cộng thẳng sẽ ra trên 100% |
| 2. Trả lời câu hỏi bật lên giữa video | **Không có dấu vết trực tiếp.** Chỉ có `video_seeked` với `tua_qua_cau_hoi = 1` khi người học **tua vượt qua** câu hỏi (27 dòng trong cả bộ data) | `tua_tu_giay`, `tua_den_giay`, `tua_qua_cau_hoi` | **Không biết** người học có trả lời câu hỏi không, đúng hay sai. Gián tiếp: chọn sai thì có nút "Vì sao mình chọn sai câu này?" (xem dòng 5). Đây là **lỗ hổng tracking** quan trọng nhất cho câu hỏi "có hiểu bài không" |
| 3. Hỏi Snoop một câu | `05_tutor_chat` · `kenh = video_question`, `kieu = question` | `cau_hoc_vien_viet`, `cau_ai_tra_loi`, `ngay_hoc`, `vi_tri_trong_video_giay`, `do_tre_ms` | **Nói được:** hỏi gì, ở giây nào của bài, AI trả lời gì, mất bao lâu. **Không nói được:** câu trả lời có giúp người học hiểu không. Không có nút like/dislike, không có câu hỏi kiểm tra sau đó. Cột `video` ở file này là tên bản lời giảng, không nối được với mã video ở file 04, chỉ nối được theo `ngay_hoc` |
| 4. Bạn học AI lên tiếng → mình trả lời | `06_ai_classmate_messages` (lời AI hiện ra) + `05_tutor_chat` · `kenh = video_discussion_reply`, `kieu = reply` | 06: `agent`, `loi_ai_ma`, `vi_tri_trong_video_giay` · 05: `dang_tra_loi_loi_ai_ma`, `loi_ai_dang_duoc_tra_loi` | **Nói được:** AI nói gì, người học có đáp lại không. Xem lại đoạn đó thì lời AI **hiện lại và bị ghi thêm một dòng**, nên số dòng ở 06 lớn hơn số lời AI khác nhau. Gõ `@tên` thì ghi là `kieu = mention` (88 tin) |
| 5. Bôi đen slide, bấm hỏi | `05_tutor_chat` · câu tự điền "giải thích giúp mình đoạn này trong bài giảng: …" (tương tự nút "Vì sao mình chọn sai câu này?") | `cau_hoc_vien_viet` | **Dấu vết có thể nói sai:** câu này nằm chung file và chung `kieu = question` với câu người học tự gõ. Không có cột nào đánh dấu là "bấm nút", phải nhận ra qua mẫu câu (**539 / 2.213 tin** trên data gốc: 434 bôi đen slide + 105 nút câu sai, trong đó có 1 tin `T01943` ghép thêm câu hỏi phía sau). Tính đó là "người học chủ động hỏi AI" thì số bị thổi lên |
| 6. Viết một ý trong Sổ hiểu bài, nhờ nhận xét | `08_notebook_events` · `so_hieu_bai_opened` → `so_hieu_bai_reviewed` → `so_hieu_bai_closed`; `07_notebook_entries` (bản cuối) | 08: `so_y_da_viet`, `lan_nho_nhan_xet`, `so_giay` · 07: `che_do`, `so_lan_nho_nhan_xet`, `snoop_nhan_xet` | **Nói được:** viết ý nào, nhờ nhận xét mấy lần, có viết lại không. **Không nói được:** 07 chỉ lưu **bản cuối**, mất các bản nháp nên không thấy người học tiến bộ ra sao. `so_hieu_bai_closed` chỉ có **19 dòng** so với **499** lần `opened` — và **cả 19 dòng đều chỉ xuất hiện ngày 30/11** (từ 2 tài khoản), tức sự kiện đóng tab mới được bật ở ngày cuối của bản xuất nên **không tính được thời gian dùng sổ** trên toàn giai đoạn |
| 7. Thấy **chuỗi ngày học (streak)** trên thanh trên cùng của app (biểu tượng 🔥 kèm con số, xem góc trên bên phải `img/snoop-1.png`) | **Không có trong data.** Không file nào có sự kiện hay cột về streak: `su_kien` ở 02 chỉ có `logged_in`, `logged_out`, `session_started`, `view_opened`, và không có màn `streak` trong `man_hinh` | — | **Phát hiện:** data xuất ngày 30/11, cũ hơn app, nên streak ra mắt sau hoặc chưa được ghi log. **Hệ quả:** không đo được streak có kéo người học quay lại không, cũng không biết người học có nhìn hay bấm vào streak không. Có thể **tự tính lại** chuỗi ngày có hoạt động từ 02/04/05 nhưng đó là số mình tự suy, chưa chắc khớp với luật app đang dùng (ngày nào thì tính, ngày nghỉ có làm đứt chuỗi không). Lưu ý: streak đếm theo **ngày**, trong khi nhịp tự nhiên của Preclass là **theo buổi học** (xem Bước 3), nên streak có thể đẩy người học vào app mỗi ngày mà không học thêm gì: cần một chỉ số canh chừng khi đầu tư vào streak |
| 8. Bấm nút **mốc bài giảng** dưới câu trả lời của Snoop ("Trong bài giảng ở ▷ Phần 1 · 02:45", xem `img/snoop-1.png`, `img/snoop-2.png`, `img/snoop-3.png`) | **Không có sự kiện riêng.** Bấm vào thì video nhảy tới mốc đó, có lẽ chỉ để lại một dòng `video_seeked` ở 04 | 04: `tua_tu_giay`, `tua_den_giay` |  **Dấu vết có thể nói sai:** một lần nhảy do bấm mốc trông y như người học tự kéo thanh tua, không phân biệt được. Và 05 không có cột nào lưu các mốc Snoop đưa ra. Vì vậy **không đo được** người học có quay lại xem đoạn giảng sau câu trả lời của AI không. Đây lại là dấu vết gần nhất với "AI trả lời xong rồi người học làm gì tiếp" (xem Core Action Card dòng Trợ giảng AI) |
| 9. Thấy dòng **"Đã khôi phục phiên học"** và **"Đang đồng bộ trực tiếp"** trên băng "Lớp học AI trực tiếp" | **Không có trong data.** 02 không có sự kiện khôi phục phiên, cũng không có cột nào ghi trạng thái đồng bộ | — | Gián tiếp: `video_opened` có `mo_tu_giay` > 0 khi xem tiếp chỗ cũ, nên biết là *xem tiếp*, nhưng không biết là app tự khôi phục hay người học tự tua. **Không nói được:** người học có đang học cùng lúc với lớp trực tiếp không. Nếu app có chế độ học đồng bộ với buổi lớp thì đây là thông tin quan trọng cho nhịp "theo buổi học" ở Bước 3, nhưng data không có |
| 10. Các nút giao diện khác: **ghi chú cá nhân** (biểu tượng sổ góc phải khung trao đổi, có badge số trên `img/snoop-2.png`, `img/snoop-3.png`), **phụ đề (CC) có thể bôi đen để hỏi tutor** (thấy ở tooltip trên `img/snoop-3.png`), **chuông thông báo**, **chế độ tối**, **"Chuyển phần tiếp theo"** | **Không có trong data**, trừ tốc độ phát: `toc_do_phat` ở `video_segments_flushed` (04) | 04: `toc_do_phat` | Ghi chú cá nhân và thao tác bôi đen phụ đề để hỏi tutor là tính năng mới chưa tách dấu vết trong bản xuất 30/11. Phần lớn nút còn lại là thao tác giao diện, ít liên quan trực tiếp tới việc hiểu bài nên không cần ghi log. Riêng **thông báo** đáng chú ý: không biết người học quay lại vì thông báo nhắc hay vì tự cần, nên khi đo retention ở Chặng 2 không tách được "quay lại tự nhiên" và "quay lại do được nhắc" |

> *Ghi chú phạm vi số liệu Chặng 1:* Các con số khám phá nhanh ở trên (`72/2.001`, `539/2.213`, lượt mở video/phiên) được tính trên **data gốc trước khi lọc tài khoản test/UAT**. Việc lọc tài khoản và tính bộ số chính thức được thực hiện ở Chặng 2.

**Câu hỏi Snoop và câu trả lời** (ảnh chụp):

- Người 1 (Nguyễn Hoàng Trung — bấm bôi đen từ *"Generative"* trên slide, app tự điền `@Snoop giải thích giúp mình đoạn này trong bài giảng: "Generative"`): ![Snoop - người 1](./img/snoop-1.png)
- Người 2 (Trương Anh Đức — tự gõ `@Snoop LLM là gì`): ![Snoop - người 2](./img/snoop-2.png)
- Người 3 (Nguyễn Huy Hoàng — tự gõ `@Snoop giải thích kỹ hơn về Attention` ở Phần 2 bài Ngày 1): ![Snoop - người 3](./img/snoop-3.png)

**Câu trả lời đó có giúp bạn hiểu không, vì sao:**
- Người 1: Có, câu trả lời đã giúp mình hiểu từ vựng *"Generative"* (AI tạo sinh) đúng trọng tâm bài giảng một cách rõ ràng — Snoop giải thích ngắn gọn (khả năng tạo nội dung mới), phân biệt ngay để tránh nhầm với LLM, và gắn kèm 3 mốc bài giảng (`Phần 1 · 02:39`, `02:45`, `02:53`) để kiểm chứng lại. *(Đồng thời trực tiếp kiểm chứng cơ chế app tự điền mẫu câu `giải thích giúp mình đoạn này trong bài giảng: ...` khi bôi đen slide.)*
- Người 2: Câu trả lời của Snoop giúp mình hiểu vì nó đã trả lời đúng trọng tâm kiến thức đồng thời giải thích ngắn gọn và chỉ rõ mốc xuất hiện trong video (`Phần 1 · 02:45`, `03:12`).
- Người 3: Có, câu trả lời giúp mình hiểu sâu hơn về cơ chế Attention nhờ chia rõ quy trình 2 bước (tính trọng số → trộn vector), đưa ví dụ đời thường dễ hình dung (từ *"đá"* trong *"sân bóng, Nam đang đá"* vs *"nhặt một hòn đá"*), chỉ rõ cả lý do cần và giới hạn của Attention với câu mơ hồ, kèm 7 mốc bài giảng (`Phần 2 · 03:45` – `04:40`) để xem lại trực tiếp.

## Core Action Card (Bước 2)

**Core job của người học:** hiểu nội dung buổi học sắp tới **trước khi vào lớp**, để trên lớp theo kịp, hỏi được và làm được bài, thay vì nghe lần đầu.

| | Core action (ai · làm gì · với cái gì · thế nào là xong) | Core value event | Vì sao không phải chỉ là thao tác |
|---|---|---|---|
| Cả Preclass | **Người học thật** (đã lọc test/UAT) · học trước nội dung **ngày học N** · bằng video + AI + sổ · **xong** khi xem hết phần lớn video của ngày N **và** có ít nhất một lần tự diễn đạt hay tự hỏi về nội dung đó (tin tự viết hoặc một ý trong sổ), **trước hoặc trong** đợt học ngày N | Người học **xem hết và tự diễn đạt được** ít nhất một ý của bài N | "Mở app" hay "mở video" không chứng minh gì: mở rồi bỏ đi vẫn được ghi. Giá trị là hiểu bài trước lớp, nên cần một dấu vết người học **đã tiếp thu** (xem đủ) và **đã xử lý** (tự viết, tự hỏi) |
| Xem video | Người học · xem một video bài giảng · **xong** khi phần **khác nhau** đã phát đạt ≥ ngưỡng (ví dụ 80–90% `do_dai_giay`, đoạn trùng chỉ tính 1 lần), không chỉ có `video_ended` | Cặp người × video đạt ngưỡng xem hết | `video_opened` chỉ là mở. `video_ended` có thể do tua tới cuối (72 trường hợp phát dưới 50%). Thời gian phát dài có thể chỉ là để tab chạy nền |
| Trợ giảng AI | Người học · **tự viết** câu hỏi hoặc trả lời bạn học AI về nội dung bài (không tính tin bấm nút, tin cộc lốc) · **xong** khi sau câu trả lời của AI, người học **đi tiếp được**: hỏi sâu hơn về cùng ý, nêu ý riêng có lý do, hoặc quay lại xem tiếp video | Một lượt hỏi đáp mà người học **tự viết** và có lượt tiếp theo ở mức đào sâu/kiến tạo (`hoi_sau`, `neu_y_rieng` theo bộ nhãn A ở Chặng 3) | "AI đã trả lời" là **output** của sản phẩm. Nhắn AI nhiều có khi vì AI mãi chưa trả lời trúng. Gần 1/4 tin là câu app tự điền. Data **không có** dấu vết "đã hiểu", phải suy từ lượt tiếp theo |
| Sổ hiểu bài | Người học · viết lại một ý chính **bằng lời mình** · nhờ Snoop nhận xét · **xong** khi đã nhận nhận xét và **viết lại / nhờ nhận xét lần 2** (hoặc trả lời đúng khi ôn tập) | `so_lan_nho_nhan_xet` ≥ 2 trên một ý, hoặc có `tra_loi_khi_on_tap` | `so_hieu_bai_opened` chỉ là mở tab (499 lần mở, rất ít người viết). Một lần nhờ nhận xét mới là nhận output. Sửa theo nhận xét mới cho thấy người học đã tiếp thu |

> Câu hỏi bảo vệ có thể gặp: *"Sao không lấy 'gửi tin cho AI' làm core action?"* → Vì đó là output: tăng có thể do AI trả lời kém (phải hỏi lại) hoặc do bấm nút. Bọn mình đo cái **người học làm được sau** câu trả lời.

## Kết luận nhịp (Bước 3)

> Với người học Preclass, core action (học trước nội dung ngày học N) **thường xảy ra theo đợt, dồn vào 1–2 ngày quanh buổi học N**, chủ yếu vào ngày thường và theo giờ học/giờ trước lớp, vì người học dùng app để chuẩn bị cho buổi lớp theo lịch khoá chứ không phải thói quen hằng ngày. Vì vậy **nhịp đo hợp là theo buổi học (hoặc theo tuần học)**: "người học có học bài N quanh buổi N không", **không phải DAU**. Người vào app 2–3 lần mỗi tuần đúng đợt bài mới vẫn là người dùng tốt.

**Quan sát từ `02_app_sessions.csv` và `04_video_events.csv`:**

1. **Nội dung mỗi ngày học được xem dồn vào 1–2 ngày rồi giảm hẳn** (đếm `video_opened` theo `ngay_hoc` × ngày dương lịch):

   | Ngày học | Ngày có nhiều lượt mở nhất | Lượt mở ngày đó | Ngày đứng thứ hai |
   |---|---|---:|---|
   | 3 | 11/11 | 230 | 10/11 (174) |
   | 5 | 12/11 | 234 | 13/11 (87) |
   | 6 | 13/11 | 263 | 16/11 (79) |
   | 7 | 14/11 | 170 | 16/11 (85) |
   | 8 | 16/11 | 330 | 17/11 (91) |
   | 9 | 17/11 | 208 | 18/11 (84) |

   Cứ mỗi ngày làm việc có một ngày học mới (13/11 là thứ Sáu thì ngày học 7 dời sang thứ Bảy 14/11, ngày học 8 sang thứ Hai 16/11). Đây là **nhịp theo buổi học**.

2. **Phiên dùng app dồn vào ngày thường** (`session_started` theo thứ): T2 440 · T3 382 · T4 255 · T5 262 · T6 325 · **T7 163 · CN 112**. Có hai giờ cao điểm là **9h (380 phiên)** và **14h (198)**, giống giờ ngay trước hoặc trong buổi lớp.

3. **Có hai đợt (khoá) khác nhau:** ngày học 26–27 được xem vào **13–15/10**, còn ngày học 1–15 vào **09–30/11**. Khi tính retention theo nhịp buổi học, phải tách theo khoá hoặc nhóm lớp, không gộp theo ngày dương lịch.

4. **Đuôi dài:** ngày học 1 còn được mở nhiều vào 27/11 (284 lượt). Có thể là ôn lại hoặc người vào muộn học bù. Nhịp thật là "dồn theo đợt bài mới, cộng thêm ôn tập lẻ tẻ".

**Nhịp thật có khớp với điều nhóm đoán không?**
Trước khi xem data, nhóm đoán người học vào app ngay trước mỗi buổi học, theo lịch khoá. Data xác nhận điều này: nội dung ngày học N dồn vào 1–2 ngày, và phiên dùng app tập trung vào ngày thường, cao điểm lúc 9h. Điểm làm nhóm bất ngờ là đuôi dài: ngày học 1 vẫn được mở 284 lần vào 27/11, gần ba tuần sau đợt chính. Vậy nhịp thật không chỉ là học trước buổi lớp mà còn có ôn lại hoặc học bù, và cách đo retention phải tính tới việc người học quay lại bài cũ.
