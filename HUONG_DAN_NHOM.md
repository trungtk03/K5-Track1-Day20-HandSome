# HƯỚNG DẪN NHÓM HANDSOME · GIẢI THÍCH SỐ LIỆU & CHEAT-SHEET BẢO VỆ (CHẶNG 1–4 HOÀN CHỈNH)

> **Mục đích file này:** Tài liệu nội bộ cho cả 3 thành viên (**Nguyễn Hoàng Trung · Trương Anh Đức · Nguyễn Huy Hoàng**) để:
> 1. Nắm chắc **toàn bộ con số xuyên suốt Chặng 1 → Chặng 4** (phục vụ phần **Bảo vệ 5 phút — 15 điểm**).
> 2. Có sẵn **bộ 12 câu hỏi "xoáy" + câu đáp gọn** cho cả 4 chặng để bất kỳ thành viên nào cũng trả lời mạch lạc.
> 3. Rà soát trọn vẹn **8 tiêu chí tự soi trước khi nộp** trước hạn **23:59 thứ Sáu, 04/12/2026**.
>
> *Lưu ý nộp bài:* File này chỉ chứa số tổng hợp và hướng dẫn, không chứa chữ dài của người học nên an toàn trên repo Public; nhóm có thể giữ làm tài liệu bảo vệ hoặc xóa trước khi push nếu muốn thư mục gốc gọn đúng mẫu ban đầu.

---

## 1. Bức tranh tổng thể & Câu trả lời chốt cho sếp (Chặng 1 → Chặng 4)

Câu hỏi của sếp có **2 vế**:
1. *"Sản phẩm có đang giúp người học hiểu bài trước buổi lớp không?"*
2. *"Tính năng AI có đáng đầu tư tiếp không?"*

**Kết luận cuối cùng (đã chứng minh trọn vẹn qua 4 chặng):**
> **CÓ một phần** *(giúp rõ rệt nhóm vượt ngưỡng kích hoạt nhưng độ phủ học sâu còn hẹp)*, và **tính năng AI ĐÁNG đầu tư tiếp nhưng PHẢI đầu tư có chọn lọc vào chất lượng định tuyến/đào sâu thay vì mở rộng dàn trải.**

**Mạch lập luận 4 chặng (khớp 100% giữa `1-product.md`, `2-metrics-dashboard.md`, `3-labeling/`, `4-segments.md` và Dashboard):**
- **Bối cảnh sạch (Chặng 1–2):** 2.115 TK → lọc **80 TK** test/UAT/nội bộ (`dev` 5, `labcoach-k3` 21, `(không ghi)` 53, hành vi QA/UAT **`HV34D7BF`** 1) còn **2.035 TK sạch**, trong đó **673 người hoạt động (33,1%)** (`1.362 TK = 66,9%` chưa từng mở app).
- **Sản phẩm CÓ giúp nhóm vượt ngưỡng kích hoạt, nhưng rò rỉ mạnh ở bước đầu (Chặng 2):**
  - Chỉ **42,0%** (`213/507`) đạt Activation 7 ngày và **19,2%** (`113/588`) đạt North Star (*Học thật*).
  - Nhưng ai đạt giá trị ngay Tuần 1 thì quay lại Tuần 2 đạt **65,2%** (học thật **45,1%**), gấp **2,2×** (và **4,5×** về học thật) nhóm Tuần 1 chỉ xem lướt (**29,7%** / **9,9%**).
  - Video: rơi **44,4%** trong 5% đầu, nhưng qua 10% thì **80,0%** xem tới 80%. Video **< 5 phút** xem hết **51,4%**, còn **≥ 5 phút** tụt còn **20,9%** (giảm 2,5×).
- **Độ sâu thực chất của chat AI còn nông ở số đông, nhưng đối thoại nhiều lượt lại kéo lên Kiến tạo (Chặng 3):**
  - Trên **300 tin sạch (`seed=42`, Gemini Flash Prompt v2, khớp `29/30 = 96,7%`, tập giữ kín `14/15 = 93,3%`)**: **62,7%** ở Mức 0–1 (`bam_nut` gồm nghi chép **35,3%**, `coc_loc` 11,3%, `ngoai_bai` 8,3%, `dap_ngan` 7,7%); chỉ **37,3%** Chủ động trở lên và **14,0%** thực sự Đào sâu/Kiến tạo (`hoi_sau` 9,7% + `neu_y_rieng` 4,3%).
  - Về nhu cầu (Bộ B, `khac = 0%`): **Hiểu khái niệm 46,3%**, **Không về học 19,7%**, **Làm quiz/lab 12,7%**, **Thảo luận bạn học AI 11,0%** — riêng nhánh thảo luận bạn học AI đóng góp tới **7/13 (`53,8%`) tổng số tin `neu_y_rieng`**!
- **Phân nhóm & Kiểm định 4 Pro user thật (Chặng 4):**
  - Phân nhóm **không vòng lặp** (không dùng biến video) trên `673` người: **Ghé qua 56,0%** (`377`), **Học đều 36,1%** (`243`), **Pro user 7,9%** (`53`, `0%` test/UAT, đã loại bẫy bấm nút `HV0C9965`/`HV88FD8F`).
  - Pro user vượt trội ở cả 3 tính năng: xem hết cặp video **63,5%** (TB `12,9` video) vs `47,6%` (*Học đều*) & `10,6%` (*Ghé qua*); reply AI **49,1%** vs `5,8%` & `5,6%`; viết Sổ hiểu bài **20,0%** (`9/45`, `7/9` sửa lần 2) vs `5,4%` & `7,3%`.
  - Đọc kỹ **4 Pro user thật (`AI20K L3–4`, 151 tin dán nhãn + 20 câu AI chấm tay)**: **3/4 sâu thật** (`HVFE6ABE`, `HV2CCF09`, `HV7136A2`: `17,6%–38,5%` Mức 3–4, xem `63%–93%` video) vs **1/4 nhắn nhiều nông** (`HV2F457E`: `4/17` video, `46,9%` ngoài bài/hành chính).
  - **Phát hiện kỹ thuật đắt giá nhất:** **6/20 (`30%`)** câu AI trả lời cho Pro user mắc lỗi nặng: (a) **khóa ngữ cảnh quiz `dang_lam_bai`** (`T01707`, `T01877`, `T00918`); (b) **cắt grounding quá hẹp theo mốc giây `pos`** gây từ chối nhầm / dán mác *"ngoài bài"* nhầm (`T00833`, `T01431`, `T01018`, `T01214`, `T01378`).

---

## 2. Giải thích chi tiết từng con số (Cheat-sheet Bảo vệ 5 phút)

### A. Quy tắc lọc tài khoản (Ngã rẽ N1 — BẮT BUỘC DÙNG CHUNG CHO CHẶNG 2, 3, 4)

Từ **2.115** tài khoản gốc, nhóm lọc **80 tài khoản** → còn **2.035 tài khoản sạch** (**673** có hoạt động):

| Nhóm bị lọc | Số TK | Có hoạt động | Bằng chứng để trả lời coach |
|---|---:|---:|---|
| `dev` | 5 | 3 | Tên nhóm kỹ sư (`HV11B9E8`, `HV3A97C8`, `HVE51EB5`). Tạo 134 tin chat (từng đứng #1 và #4 toàn app), dùng kênh cũ `session_question` (9/13 dòng) |
| `labcoach-k3` | 21 | 0 | Đội lab coach hỗ trợ lớp, không phải học viên |
| `(không ghi)` | 53 | 9 | Tạo rải rác ngoài 2 đợt nhập lớp (10/09 & 05/11), rơi đúng ngày ra tính năng/bài mới (`13/10`, `17/11`, `26/11`, `29/11`), có tài khoản hỏi *"slide này ai làm"*, spam *"hi"*, tạo bản Sổ rỗng `""` ngày 17/11 |
| **`HV34D7BF`** *(ẩn trong `AI20K Level 3-4`)* | 1 | 1 | **Phát hiện hành vi QA/UAT cực đắt giá:** (1) `logged_out = 42` lần (**64,6%** toàn app, trong khi mọi học viên thật đều ≤ 1); (2) đăng nhập đầu tiên 11:11 ngày 05/11 rồi đăng xuất sau 21 giây; (3) tài khoản `AI20K` duy nhất dùng `session_question`; (4) mở Sổ sớm nhất 11:35 ngày 17/11 (0 bài viết) và là **người duy nhất** test Bảng thẻ (`3/3` lượt) ngày 30/11 |

**Đoạn code Python chuẩn để Đức & Hoàng dùng chung tập sạch ở Chặng 3–4:**
```python
excluded_ids = {
    r["ma_hv"] for r in d01
    if r["nhom_lop"] in ("dev", "labcoach-k3", "(không ghi)")
} | {"HV34D7BF"}

clean_ids = {r["ma_hv"] for r in d01} - excluded_ids  # đúng 2.035 tài khoản
```

> **Lưu ý khi coach hỏi *"Sao số Chặng 1 hơi khác Chặng 2?"*:**
> Các số khám phá nhanh ở `1-product.md` (`72/2.001` cặp `video_ended` < 50%, `539/2.213` tin bấm nút, `499` mở sổ) tính trên **data gốc chưa lọc** (vì việc lọc tài khoản nằm ở Chặng 2). Sau khi lọc 80 TK ở Chặng 2, các số sạch tương ứng là `61/1.972` cặp `video_ended` < 50%, `522/2.027` tin bấm nút, `705/764` dòng sự kiện sổ `08`.

---

### B. Mốc thời gian của 8 file & các mẫu số chuẩn (Ngã rẽ N2)

Vì các file bắt đầu ghi ở những ngày khác nhau, **tử số và mẫu số bắt buộc phải cùng cửa sổ thời gian**:

| Cửa sổ thời gian | Lý do chọn mốc này | Số người hoạt động sạch | Dùng làm mẫu số cho chỉ số nào? |
|---|---|---:|---|
| Toàn kỳ (`16/09–30/11`) | Hợp mọi file hành vi (`02, 04, 05, 07, 08`) — cứu được **73 học viên K4** chỉ có chat tháng 9 trước khi `02` bật ngày 25/09 | **673** | Tỷ lệ quay lại toàn kỳ (`≥ 2` ngày hoạt động: `411/673 = 61,1%`), tổng quy mô phân nhóm Chặng 4 |
| Từ `06/10/2026` | Ngày file `04_video_events.csv` bắt đầu ghi | **588** *(583 có mở video)* | North Star Học thật (`113/588 = 19,2%`), tỷ lệ người xem hết ≥ 1 video (`207/588 = 35,2%`) |
| Từ `07/10/2026` | Ngày cả 4 file chính (`02, 04, 05, 06`) đều đã ghi đầy đủ | **587** | Tỷ lệ người tự viết AI (`174/587 = 29,6%`), tỷ lệ chat AI tính cả bấm nút (`204/587 = 34,8%`) |
| `06/10 – 23/11/2026` | Có log video `04` và đủ trọn cửa sổ 7 ngày trước hạn xuất `30/11` | **507** | Activation 7 ngày đầu (`213/507 = 42,0%`) |
| Tuần 1 K5 (`09–15/11`) | Đợt học chính đầu tiên của lớp `AI20K Level 3-4` | **396** | Retention Tuần 1 → Tuần 2 (`176/396 = 44,4%`; Học thật W2: `97/396 = 24,5%`) |
| Từ `17/11/2026` | Ngày **Sổ hiểu bài** chính thức ra mắt | **313** | Phễu Sổ hiểu bài: Mở `112/313 = 35,8%` → Viết `25/313 = 8,0%` → Sửa lần 2 `16/25 = 64,0%` (`5,1%` của 313) |

---

### C. Bảng tra nhanh 6 thẻ KPI & 6 biểu đồ Dashboard (để đọc vanh vách khi bảo vệ)

| Thẻ / Biểu đồ | Con số chính | Công thức & nguồn file | Nếu tính cách khác thì ra bao nhiêu? |
|---|---|---|---|
| **KPI 1 · North Star (Học thật)** | **19,2%** (`113/588`) · K5: W1 `14,1%` → W2 `23,2%` → W3 `9,8%` | Người sạch hoạt động từ `06/10` đạt **ĐỒNG THỜI** ≥ 1 video unique ≥ 80% (`03, 04`) **VÀ** ≥ 1 tin tự viết (`05`) hoặc ≥ 1 ý sổ (`07`) | Nếu đổi điều kiện VÀ → HOẶC (chỉ cần 1 trong 2) ở K5 W1 sẽ lên `41,4%` (`164/396`) |
| **KPI 2 · Activation 7 ngày** | **42,0%** (`213/507`) | Người mới (`min_date` trong `06/10–23/11`) đạt ≥ 1 video ≥ 80% **hoặc** ≥ 1 tin tự viết/ý sổ trong 7 ngày từ ngày đầu dùng app | Nếu chỉ tính xem hết video: `35,5%` (`180/507`). Nếu bắt buộc cả hai trong 7 ngày: `16,4%` (`83/507`) |
| **KPI 3 · Retention W1→W2 (K5 L3–4)** | **44,4%** (`176/396`) · Học thật: **24,5%** (`97/396`) | Người `AI20K Level 3-4` hoạt động W1 (`09–15/11`) có ≥ 1 **ngày hoạt động** ở W2 (`16–22/11`) | Nếu tính bằng `session_started` ở W2 → tụt mạnh còn **26,3%** (`104/396`, lệch `-18,1` điểm % vì người học để mở tab không tạo session mới!) |
| **KPI 4 · Video xem hết thật** | **42,6%** (`2.088/4.897` cặp) | Gộp đoạn trùng `merge_intervals(cac_doan_da_xem) / do_dai_giay ≥ 80%` trên `4.897` cặp có độ dài (loại 30 cặp rơi vào 6 video thiếu `do_dai_giay`) | Ngưỡng `≥ 90%`: **41,4%** · Dùng `video_ended`: **40,3%** (`1.972/4.897`, dính 61 cặp ảo < 50% và sót 203 cặp thật) · Cộng thẳng không gộp trùng: **43,5%** (944 cặp > 100%, max 780%) · Chia theo lượt `video_opened`: **23,4%** (`2.220/9.504`) |
| **KPI 5 · Tự viết hỏi/đáp AI (Chặng 2–3)** | **29,6%** (`174/587`) · Độ sâu Chặng 3: **37,3%** chủ động+, **14,0%** sâu/kiến tạo | Người sạch từ `07/10` có ≥ 1 tin tự viết (không tính nút bấm/nghi chép **35,3%** & cộc lốc/ngoài bài **19,7%** theo Chặng 3) | Tính cả bấm nút (từ 07/10): **34,8%** (`204/587`) · Tính toàn kỳ 16/09–30/11: **38,6%** tự viết (`260/673`) / **43,1%** tất cả (`290/673`) · AI độc lập tính sai lệch mốc: **47,95%** (`293/611`) |
| **KPI 6 · Sổ hiểu bài & Canh chừng** | Viết: **8,0%** (`25/313`) · Sửa lần 2: **64,0%** (`16/25`) | `07_notebook_entries` (`hoc_vien_viet` khác rỗng, `so_lan_nho_nhan_xet ≥ 2`) trên `313` người hoạt động từ `17/11`. Guardrail: `3,1%` `video_ended` ảo, `35,3%` bấm nút/chép, `49,0%` chuyển tab, `0,1%` AI chậm > 10s | Coi mở tab là dùng: **35,8%** (`112/313`) · Chia nhầm cho 673 người toàn kỳ: **3,7%** · Chia nhầm cho 2.035 TK: **1,2%** |
| **Biểu đồ B1 · Video drop-off** | Rơi **44,4%** ở 5% đầu; qua 10% thì **80%** xem tới 80% | Đếm % trong `4.897` cặp có độ phủ unique `≥ X%` ở mỗi nấc 5% | Video `< 5p`: **51,4%** (`1.794/3.489`) · `5–10p`: **22,0%** (`281/1.276`) · `10–15p`: **9,8%** (`12/123`) |
| **Biểu đồ B2 · Scatter AI** | **48,1%** tin ở Ngày 1 & 4; **83,2%** có tọa độ ở phút 0–3 | `1.310 / 2.027` tin sạch có `vi_tri_trong_video_giay` & `ngay_hoc`, tách `835` tự viết vs `475` bấm nút | Lưu ý: `717` tin không có tọa độ giây nên scatter chỉ vẽ `1.310` tin; vẫn ghi rõ trên tiêu đề biểu đồ |
| **Biểu đồ B3 · Nhãn AI Chặng 3** | **62,7%** Mức 0–1 · **14,0%** Mức 3–4 · `khac = 0%` | Mẫu 300 tin sạch (`seed=42`, Gemini Flash Prompt v2, khớp `29/30`): Bộ A (ICAP) & Bộ B (Nhu cầu) | Bấm nút app là `25,0%` (`75/300`), thêm `31` tin nghi chép slide/AI (Luật 10) thành `35,3%` (`106/300`) |
| **Biểu đồ B4 · Sổ theo ngày** | Đỉnh **27/11**: `44` mở · `9` viết · `7` sửa | Người duy nhất theo từng ngày `17/11–30/11` từ `08` (`opened`, `reviewed lan ≥ 2`) và `07` (`tao_luc_vn`/`cap_nhat_luc_vn`) | Ngày thường (`17–26/11` & `28–30/11`) chỉ `4–11` mở và `0–4` viết/ngày → đột biến 27/11 là do tác động ngoài (đợt ôn Ngày 1) |
| **Biểu đồ C1–C2 · Phân nhóm Chặng 4** | Ghé qua **56,0%** · Học đều **36,1%** · Pro **7,9%** | Phân nhóm `673` người theo ngày HĐ × chủ động AI/Sổ (không dùng video); so Video (`10,6%`/`47,6%`/`63,5%`), Reply AI (`5,6%`/`5,8%`/`49,1%`), Viết Sổ (`7,3%`/`5,4%`/`20,0%`) | 4 Pro user kiểm tay: `3/4` sâu thật vs `1/4` nhắn nhiều nông (`HV2F457E`); `6/20` câu AI lỗi định tuyến/grounding |

---

## 3. Bộ 12 câu hỏi "xoáy" khi bảo vệ 5 phút & cách đáp gọn

1. **Coach: *"Sao các bạn lại loại `HV34D7BF` trong khi nó nằm ở lớp `AI20K Level 3-4`?"***
   → **Đáp:** Vì 4 bằng chứng hành vi không học viên thật nào có: đăng xuất **42 lần** (chiếm 64,6% toàn app, mọi học viên khác đều ≤ 1), đăng nhập rồi đăng xuất ngay trong 21 giây sáng 05/11 (4 ngày trước lịch học), là tài khoản `AI20K` duy nhất dùng kênh cũ `session_question`, và là tài khoản mở Sổ hiểu bài đầu tiên (11:35 ngày 17/11, bấm lướt 4 module trong vài giây, 0 bài viết) kiêm người duy nhất test Bảng thẻ ngày 30/11.
2. **Coach: *"Số AI độc lập ra `47,95%` dùng Snoop — sao các bạn nói AI sai?"***
   → **Đáp:** AI lấy tử số `293` người từ file `05_tutor_chat` (bắt đầu ghi từ **16/09**, gồm 73 học viên K4 chỉ chat tháng 9) đem chia cho mẫu số `611` người từ file `02_app_sessions` (mới ghi từ **25/09**). Tử số chứa nhiều người không hề nằm trong mẫu số! Ngoài ra AI không lọc 80 TK test/UAT và không tách 25,8% tin bấm nút. Khi đồng bộ đúng mốc `07/10`, tỷ lệ thực là **29,6%** (tự viết) / **34,8%** (tính cả bấm nút).
3. **Coach: *"Làm sao sinh ra `video_ended` mà chưa xem hết? Kiểm tay 10 cặp có phát hiện gì không?"***
   → **Đáp:** Chỉ cần tua sát cuối rồi để chạy hết là sinh `video_ended` (có 61 cặp sạch có `video_ended` nhưng unique < 50%). Khi kiểm tay 10 cặp (`seed=2026`, khớp **9/10**), bọn em phát hiện 2 ca rất rõ: (i) cặp `#4 HVD29C27` mở từ 440.7s và chỉ **1 giây đồng hồ sau** trình phát flush hẳn `[440.7-845.2]` + `video_ended` (luật `≥ 80%` chặn đúng `47,9%`, còn `video_ended` sẽ sai); (ii) cặp `#10 HVEB835D` lệch biên vì video 2 phút nhưng chuyển tab `hidden` 4 lần, nên bọn em đưa tỷ lệ chuyển tab (`49,0%`) vào chỉ số canh chừng.
4. **Coach: *"Tại sao nhóm chỉ bấm nút AI (75,2%) lại xem hết video cao hơn nhóm tự viết (55,6%)?"***
   → **Đáp:** Đây là tương quan, không phải nhân quả, vì có thiên lệch chọn lọc (selection bias): ai xem càng nhiều video có slide/câu hỏi cuối bài thì càng có nhiều cơ hội bấm nút *"giải thích đoạn này"* hay *"Vì sao mình chọn sai câu này?"* (ví dụ `HV0C9965` bấm 72/72 lần, `HV88FD8F` bấm 47/47 lần). Kiểm định Chặng 3–4 đã xác nhận: bấm nút thuần chỉ ở Mức 1 (thụ động), còn nhóm Pro user sâu thật (như `HVFE6ABE`) dùng nút bấm làm điểm mở đầu rồi **hỏi đào sâu tiếp** — vừa đạt `63,5%` video vừa đạt `17,6%–38,5%` Mức 3–4.
5. **Coach: *"Sao không tính Retention theo DAU hay theo `session_started`?"***
   → **Đáp:** Hai lý do từ data: (1) Ở Chặng 1, lượt mở bài ngày N dồn vào 1–2 ngày quanh buổi học, phiên dồn ngày thường (T2–T6) và 9h/14h → nhịp tự nhiên là **theo buổi/tuần học**, không phải mỗi ngày; (2) Nếu tính theo `session_started`, Retention W1→W2 tụt oan từ **44,4%** xuống **26,3%** vì có **107 người học** mở tab để qua nhiều ngày (chỉ phát sinh ≤ 1 `session_started` nhưng vẫn học ở ≥ 2 ngày khác nhau).
6. **Coach: *"Tại sao `so_hieu_bai_closed` chỉ có 19/499 dòng?"***
   → **Đáp:** Kiểm tra ngày ghi cho thấy **cả 19 dòng đều chỉ xuất hiện ngày 30/11** (6 dòng từ `HV34D7BF` test và 13 dòng từ học viên `HV9F4685`). Tức sự kiện đóng tab mới được bật ở ngày cuối bản xuất, nên không thể dùng cặp `opened/closed` để tính thời gian dùng sổ.
7. **Coach: *"Đội sản phẩm có thể 'gian' North Star của các bạn bằng cách nào?"***
   → **Đáp:** Họ có thể cắt nhỏ video còn 30 giây hoặc thêm nút bấm tự điền câu mẫu không gắn dấu hiệu nhận diện để đẩy tỷ lệ "xem hết + có tin AI" lên. Vì vậy nhóm đặt **4 chỉ số canh chừng** (`video_ended` ảo, tỷ lệ bấm nút, tỷ lệ chuyển tab, độ trễ AI) và nối với **Bộ nhãn A ở Chặng 3** để kiểm độ sâu thực chất.
8. **Coach: *"Sổ hiểu bài chỉ có 8% người viết — vậy có nên bỏ luôn không?"***
   → **Đáp:** Không nên bỏ vội. Trong `313` người hoạt động từ 17/11, tới **35,8%** (`112` người) đã chủ động mở tab xem thử, và trong `25` người đã viết thì tới **64,0%** (`16/25`) chịu khó sửa lại để nhờ Snoop nhận xét lần 2! Ở Chặng 4, tỷ lệ viết Sổ ở Pro user còn đạt **20,0%** (`9/45`, `7/9` sửa lần 2). Nút thắt nằm ở "nỗi sợ trang trắng" (`mở → viết` 22,3%) — nên thêm khung gợi ý 1 dòng thay vì bỏ tính năng.
9. **Coach: *"Prompt v2 nhảy từ 83,3% lên 96,7% — có bị học vẹt (rò rỉ dữ liệu) từ 30 tin tay không?"***
   → **Đáp:** Không. Nhóm chia cứng 30 tin thành 2 nửa: chỉ soi lỗi trên **15 tin đầu (`stt 1–15`)** (sửa lỗi `T00399` ở Luật 3 và văn phong chung của Luật 10 từ `stt 7` + Pha 2), tuyệt đối không trích ví dụ từ `stt 16–30`. Kết quả trên **15 tin giữ kín (`stt 16–30`)** tăng thật từ **11/15 (`73,3%`) → 14/15 (`93,3%`)** (+20 điểm %), và vẫn còn 1 ca biên trung thực `T01301` (`stt 20`) do thiếu câu hỏi giữa của Snoop.
10. **Coach: *"Tại sao Luật 10 (`nghi chép slide`) tăng `bam_nut` từ 25,8% ở Chặng 2 lên 35,3% ở Chặng 3?"***
    → **Đáp:** Vì ngoài `75/300` (`25,0%`) tin bấm nút app rõ ràng, model bắt thêm `31/300` (`10,3%`) tin chép trực tiếp câu hỏi mẫu trên slide hoặc lời bạn học AI. Nhóm đã kiểm chéo lại bằng Python trên `05_tutor_chat.csv`: **23/31 tin trùng nguyên văn 100%** với nội dung trong các nút bấm slide của học viên khác, phần còn lại là chép lời bạn học AI (`T00235`) hoặc đề mục slide.
11. **Coach: *"Phân nhóm Chặng 4 có bị vòng lặp khi kết luận Pro user xem video cao hơn không?"***
    → **Đáp:** Hoàn toàn không. Công thức chia 3 nhóm chỉ dùng **số ngày hoạt động** và **mức chủ động AI/Sổ** (đã loại bấm nút), **không hề dùng biến xem hết video** trong định nghĩa nhóm. Vì vậy kết quả Pro user xem hết **63,5%** cặp video (TB `12,9` video) vs *Học đều* **47,6%** và *Ghé qua* **10,6%** là kiểm chứng độc lập không vòng lặp.
12. **Coach: *"Cả 4 Pro user các bạn đọc có phải đều học sâu thật không?"***
    → **Đáp:** Không — chỉ **3/4 sâu thật** (`HVFE6ABE` 17,6% Mức 3–4 & 19 ý sổ; `HV2CCF09` 21,1% Mức 3–4 với 30 lượt reply tranh luận bạn học AI; `HV7136A2` 38,5% Mức 3–4 & 6/7 ý sổ sửa lần 2). Riêng **`HV2F457E` chỉ nhắn nhiều nhưng nông**: 49 tin nhưng chỉ `10,2%` Mức 3–4, `46,9%` đòi tài liệu/chào hỏi ngoài bài, chỉ xem hết `4/17` video và chuyển tab 422 lần. Đồng thời chấm tay 20 câu AI trả lời cho 4 người này đã lòi ra **6/20 (`30%`) câu bị lỗi định tuyến quiz/grounding** của chính Snoop!

---

## 4. Tóm tắt số liệu Chặng 3 & Chặng 4 (Tra nhanh khi bảo vệ)

- **Chặng 3 (`work/3-labeling/`):**
  - Khớp tay 3 người trên `30` tin (`hand-labels.csv`): Trung–Đức **83,3%** (`κ = 0,80`), Trung–Hoàng **86,7%** (`κ = 0,84`), Đức–Hoàng **90,0%** (`κ = 0,88`), đồng thuận cả 3 là `24/30`.
  - Eval Gemini Flash: Prompt v1 **25/30 (`83,3%`)** [`14/15` + `11/15`] → Prompt v2 **29/30 (`96,7%`)** [`15/15` + `14/15`].
  - Mẫu 300 tin sạch (`labels.csv`, `seed=42`): Bộ A — `bam_nut` **35,3%**, `tu_hoi` **23,3%**, `coc_loc` **11,3%**, `hoi_sau` **9,7%**, `ngoai_bai` **8,3%**, `dap_ngan` **7,7%**, `neu_y_rieng` **4,3%** (Mức 0–1: **62,7%**, Mức 2–4: **37,3%**, Mức 3–4: **14,0%**). Bộ B (`khac = 0%`) — `hieu_khai_niem` **46,3%**, `khong_phai_nhu_cau_hoc` **19,7%**, `lam_bai_quiz_lab` **12,7%**, `thao_luan_ban_hoc_ai` **11,0%**, `tom_tat_dinh_huong` **6,0%**, `xin_vi_du_dien_giai` **2,3%**, `ho_tro_khoa_hoc_app` **2,0%**.
- **Chặng 4 (`work/4-segments.md` & Dashboard Phần C):**
  - 3 nhóm (`n = 673`): **Ghé qua 56,0%** (`377`, TB `1,3` ngày HĐ, `10,6%` video), **Học đều 36,1%** (`243`, TB `5,1` ngày HĐ, `47,6%` video), **Pro user 7,9%** (`53`, TB `7,6` ngày HĐ, `63,5%` video, `49,1%` reply AI, `20,0%` viết Sổ từ 17/11).
  - 4 Pro user (`151` tin gắn nhãn + `20` câu AI chấm tay): `HVFE6ABE` (Trung), `HV2CCF09` (Trung), `HV2F457E` (Đức), `HV7136A2` (Hoàng).

---

## 5. Checklist 8 câu tự soi trước khi nộp (Hạn: 23:59 Thứ Sáu 04/12/2026)

| # | Kiểm tra | Trạng thái cuối cùng | Bằng chứng kiểm tra |
|---|---|---|---|
| 1 | Đã lọc test, UAT, nội bộ và ghi rõ cơ sở? | **Đạt** | Lọc nhất quán `80` TK (`dev`, `labcoach-k3`, `(không ghi)`, `HV34D7BF`) ở cả Chặng 2, 3, 4; kiểm `0%` lẫn trong 53 Pro user |
| 2 | Mọi tỷ lệ trên dashboard có ghi mẫu số? | **Đạt** | Đủ mẫu số rõ ràng trên cả 6 thẻ KPI, B1–B4 và C1–C2 (`dashboard.png` & `dashboard.html`) |
| 3 | Tử số & mẫu số cùng nhóm người, cùng khoảng thời gian? | **Đạt** | Đồng bộ chặt theo mốc file: `06/10` (`588`), `07/10` (`587`), `06/10–23/11` (`507`), K5 W1 (`396`), `17/11` (`313`), toàn kỳ (`673`) |
| 4 | Luật "xem hết" đã kiểm tay và gộp đoạn trùng? | **Đạt** | `merge_intervals ≥ 80%`, kiểm tay `10` cặp (`seed=2026`) khớp `9/10` + bắt lỗi player `#4` & chuyển tab `#10` |
| 5 | Tin bấm nút đã tách khỏi tin tự viết? | **Đạt** | Tách `522` bấm nút app ở Chặng 2, bắt thêm `31/300` nghi chép slide ở Chặng 3 (`35,3%`), loại `HV0C9965`/`HV88FD8F` khỏi Pro user ở Chặng 4 |
| 6 | Nhãn model đã so nhãn tay và có số khớp (tách 15/15)? | **Đạt** | Đủ bảng nhầm lẫn 7×7, phân tích lỗi & so tách nửa `1–15` / `16–30`: v1 `25/30` (`73,3%` nửa 2) → v2 `29/30` (`93,3%` nửa 2) |
| 7 | Mỗi insight có số và mã dẫn chứng? | **Đạt** | 3 insight Chặng 2 đủ số & mẫu số; 2 insight Chặng 4 mỗi insight dẫn `≥ 4` mã tin `T…` từ `≥ 2–3` Pro user khác nhau |
| 8 | `work/` & `dashboard/` không chép chữ dài của người học, không sửa `data/` (trừ phiếu tay)? | **Đạt** | Đã chạy script kiểm tra tự động + `git diff data/` xác nhận chỉ sửa `data/hand_label_sheet.csv`; `.private/` và `.batches/` nằm trong `.gitignore` |
