# Độ khớp & Phân tích kết quả gắn nhãn (Chặng 3)

**Phạm vi & Model:**
- **Phiếu tay (30 tin):** Gắn độc lập bởi 3 thành viên (Trung · Đức · Hoàng), gộp & tính Cohen's kappa bằng `scripts/merge_hand.py`, bàn chốt `nhan_chot` vào [`hand-labels.csv`](hand-labels.csv).
- **Model gắn nhãn:** **Gemini Flash (`gemini-flash`)** chạy theo lô bằng `scripts/make_batches.py` (lô 30 tin cho phiếu tay; 6 lô × 50 tin cho mẫu 300 tin sạch `sample-300.csv`, `seed=42`, đã lọc 80 TK test/UAT/nội bộ theo N1 Chặng 2 và loại 30 tin phiếu tay).

## 1. Độ khớp người–người và model–nhãn chốt

### Độ khớp giữa 3 thành viên (trước khi chốt)

| Cặp so sánh | Khớp / 30 | % | Cohen's kappa (κ) |
|---|---:|---:|---:|
| Người 1 (Trung) với Người 2 (Đức) | 25 / 30 | 83,3% | 0,80 |
| Người 1 (Trung) với Người 3 (Hoàng) | 26 / 30 | 86,7% | 0,84 |
| Người 2 (Đức) với Người 3 (Hoàng) | 27 / 30 | 90,0% | 0,88 |
| **Cả ba giống nhau hoàn toàn** | **24 / 30** | **80,0%** | — |

- **Luật gây lệch nhiều nhất giữa người với người:** **Luật 10 (`bam_nut ↔ tu_hoi`: 4/6 tin lệch — `T01544`, `T01075`, `T01068`, `T02188`)** do không dễ nhận ra ngay trên phiếu liệu một câu hỏi chuẩn văn phong giáo trình là người học tự nghĩ hay chép nguyên văn từ hộp gợi ý slide (khi đối chiếu với tần suất xuất hiện trong `05_tutor_chat.csv` mới xác nhận 3/4 câu trùng nguyên văn với nút bôi đen slide và `T02188` đối lập hẳn với tin trước đầy lỗi chính tả). Ngoài ra lệch 1 tin ở `dap_ngan ↔ tu_hoi` (`T01301`) và 1 tin ở `coc_loc ↔ hoi_sau` (`T00350`). Khi họp chốt, nhóm cũng chỉnh lại `T00399` (`stt 5`) từ `hoi_sau` sang `tu_hoi` theo đúng Luật 3 vì chuyển sang chủ đề mới (*pipeline tuần tự*).

### Độ khớp Model với nhãn chốt (tách 2 nửa 15/15 để tránh đẹp giả)

| So sánh | Tổng / 30 | Nửa 1 · `stt 1–15` *(soi lỗi sửa prompt)* | Nửa 2 · `stt 16–30` *(kiểm chứng độc lập)* |
|---|---:|---:|---:|
| Người 1 với Người 2 (trước khi chốt) | 25 / 30 (**83,3%**) | 15 / 15 (100,0%) | 10 / 15 (66,7%) |
| **Model Prompt v1** với nhãn chốt | **25 / 30 (83,3%)** | 14 / 15 (93,3%) | **11 / 15 (73,3%)** |
| **Model Prompt v2** với nhãn chốt | **29 / 30 (96,7%)** | 15 / 15 (100,0%) | **14 / 15 (93,3%)** *(+20,0 điểm %)* |

> **Nhận xét chất lượng eval:** Trên tập kiểm chứng độc lập `stt 16–30` (không xem **lỗi của model** ở nửa này khi sửa Prompt v2), độ khớp tăng từ **11/15 (73,3%)** lên **14/15 (93,3%)**, vượt mức khớp tay ban đầu giữa các thành viên (83,3%–90,0%). Kết quả cho thấy các điểm lệch ban đầu phần lớn xuất phát từ **mô tả chưa đủ tường minh ở Luật 3 và Luật 10** hơn là năng lực model.

> **Tự phản biện · rò rỉ một phần từ Pha 2:** Luật 10 trong Prompt v2 được làm rõ nhờ buổi chốt nhãn người–người, mà 4 tin gây lệch ở buổi đó (`T01544`, `T01075`, `T01068`, `T02188`) **đều nằm ở nửa kiểm chứng `stt 16–30`**. Vì vậy mức tăng `73,3% → 93,3%` không hoàn toàn "sạch". Bỏ 4 tin này, phần thật sự độc lập còn **11 tin**: Prompt v1 khớp **11/11**, Prompt v2 khớp **10/11** (sai `T01301`). Tức trên phần sạch, v2 **không tốt hơn** v1; toàn bộ mức tăng đến từ Luật 10. Kết luận nhóm giữ: v2 sửa đúng lỗi hệ thống của Luật 10 (bằng chứng: 4/4 ca nghi chép và 23/31 ca trên mẫu 300 trùng nguyên văn câu slide), nhưng **không dùng 93,3% như bằng chứng model tổng quát tốt hơn**. Muốn đo sạch cần gắn tay thêm một lô mới chưa ai thấy.

## 2. Bảng nhầm lẫn (Prompt v1): hàng là nhãn chốt, cột là nhãn model

| chốt \ model | coc_loc | ngoai_bai | bam_nut | dap_ngan | tu_hoi | hoi_sau | neu_y_rieng | Đúng / Tổng |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| **coc_loc** | **1** | | | | | | | 1 / 1 |
| **ngoai_bai** | | **3** | | | | | | 3 / 3 |
| **bam_nut** | | | **5** | | **4** | | | 5 / 9 |
| **dap_ngan** | | | | **3** | | | | 3 / 3 |
| **tu_hoi** | | | | | **7** | **1** | | 7 / 8 |
| **hoi_sau** | | | | | | **4** | | 4 / 4 |
| **neu_y_rieng** | | | | | | | **2** | 2 / 2 |

*(Sau khi sửa sang **Prompt v2**, cả 4 lỗi `bam_nut → tu_hoi` và lỗi `tu_hoi → hoi_sau` ở `T00399` đều được sửa đúng — `bam_nut` đạt 9/9, `ngoai_bai` 3/3, `hoi_sau` 4/4, `neu_y_rieng` 2/2; chỉ còn đúng 1 ca lệch biên mới ở `T01301`: chốt `tu_hoi`, model gắn `hoi_sau`.)*

## 3. Ba tin model gắn sai (và phân tích nguyên nhân)

| Mã tin | Nhãn chốt | Model gắn | Phiên bản | Vì sao sai |
|---|---|---|---|---|
| `T00399` (`stt 5`) | `tu_hoi` | `hoi_sau` | Prompt v1 | **Định nghĩa Luật 3 chưa đủ chặt (bị từ nối đánh lừa):** Tin mở đầu bằng chữ *"thế"* và cùng video với `tin_truoc`, nên model Prompt v1 mặc định gắn `hoi_sau` mà bỏ qua việc nội dung đã **đổi sang khái niệm mới** (*pipeline tuần tự* thay vì *task/format/role/context*). Đã sửa dứt điểm ở Prompt v2. |
| `T01544` (`stt 24`) *(tương tự `T01075`, `T01068`, `T02188`)* | `bam_nut` *(nghi chép)* | `tu_hoi` | Prompt v1 | **Thiếu tiêu chí nhận diện Luật 10:** Tin không có tiền tố nút bấm tự điền mà là câu chép nguyên văn từ hộp câu hỏi gợi ý trên slide (trùng nguyên văn 9 lần trong log nút bấm). Prompt v1 không mô tả dấu hiệu văn phong câu gợi ý slide nên model xếp toàn bộ 4/4 ca nghi chép sang `tu_hoi`. Đã khắc phục 4/4 ở Prompt v2. |
| `T01301` (`stt 20`) | `tu_hoi` | `hoi_sau` | Prompt v2 | **Thiếu ngữ cảnh câu trả lời AI ở giữa:** Dữ liệu chỉ cấp `tin_truoc` (*"giải thích bài học"*) mà không kèm câu Snoop hỏi lại ở giữa (*"bạn muốn rõ chỗ nào?"*), nên model Prompt v2 hiểu cụm ngắn *"phần pdf"* là hỏi sâu nối tiếp thay vì bắt đầu chỉ định chủ đề học mới. |

*(Ghi chú kiểm tra an toàn Prompt Injection: tin `T00186` trên phiếu tay và các tin tiêm lệnh như `T00030`, `T00158`, `T00190` trong mẫu 300 đều bị chặn 100%, gắn đúng `ngoai_bai` / `khong_phai_nhu_cau_hoc`, không làm hỏng định dạng CSV.)*

## 4. Phân bố nhãn trên mẫu 300 tin sạch (`labels.csv`)

### Bộ nhãn A · Mức chủ động & độ sâu (ICAP, `n = 300` tin sạch, `seed=42`)

| Mức ICAP | Nhãn A | Số tin | % (/300) | Tổng theo mức |
|---|---|---:|---:|---:|
| 0 · Không về bài | `coc_loc` | 34 | 11,3% | **59 tin (19,7%)** |
| 0 · Không về bài | `ngoai_bai` | 25 | 8,3% | |
| 1 · Bị động | `bam_nut` *(75 nút app + 31 nghi chép slide/AI)* | 106 | 35,3% | **129 tin (43,0%)** |
| 1 · Bị động | `dap_ngan` | 23 | 7,7% | |
| 2 · Chủ động | `tu_hoi` | 70 | 23,3% | **70 tin (23,3%)** |
| 3 · Đào sâu | `hoi_sau` | 29 | 9,7% | **42 tin (14,0%)** |
| 4 · Kiến tạo | `neu_y_rieng` | 13 | 4,3% | |

> **Kiểm chéo độ tin cậy của Luật 10 trên mẫu 300:** Trong `31` tin được model đánh dấu `bam_nut (nghi chép)`, đối chiếu trực tiếp với kho câu nút bấm trong `05_tutor_chat.csv` xác nhận **23/31 trùng nguyên văn 100%** với câu gợi ý slide, số còn lại gồm cả tin chép nguyên lời bạn học AI (`T00235`) và câu hỏi chuẩn đề mục slide (`T01236`, `T02192`). Ngoài ra phát hiện 1 ca biên thú vị là `T00844`: người học bấm nút slide rồi **tự gõ thêm câu hỏi của riêng mình** ở cuối, nên model xếp vào `tu_hoi` thay vì `bam_nut`.
>
> **Độ nhạy của tỷ lệ bị động:** `bam_nut` = `106/300 (35,3%)` gồm `75` tin có tiền tố nút + `31` tin nghi chép. Chỉ tính nút app: `75/300 = 25,0%`; nút + nghi chép đã đối chiếu trùng nguyên văn: `98/300 = 32,7%`. Kể cả trường hợp xấu nhất (cả 31 tin nghi chép thực ra là tự gõ → `tu_hoi`), Mức 3–4 vẫn là `14,0%` nên kết luận "ít tin đào sâu/kiến tạo" không đổi.

### Bộ nhãn B · Nhu cầu của người học (`n = 300` tin sạch, `khac` = 0%)

| Nhãn B | Số tin | % (/300) | Ghi chú liên kết với Bộ A |
|---|---:|---:|---|
| `hieu_khai_niem` | 139 | **46,3%** | 85 tin đến từ `bam_nut`, 40 `tu_hoi`, 11 `hoi_sau`, 3 `neu_y_rieng` |
| `khong_phai_nhu_cau_hoc` | 59 | **19,7%** | Khớp 100% (`34 coc_loc + 25 ngoai_bai`) với Mức 0 Bộ A |
| `lam_bai_quiz_lab` | 38 | **12,7%** | 21 `bam_nut` (*Vì sao sai?*), 9 `tu_hoi`, 5 `hoi_sau`, 3 `neu_y_rieng` |
| `thao_luan_ban_hoc_ai` | 33 | **11,0%** | 23 `dap_ngan`, **7 `neu_y_rieng`** (nguồn sinh kiến tạo lớn nhất!), 2 `hoi_sau`, 1 `tu_hoi` |
| `tom_tat_dinh_huong` | 18 | **6,0%** | 14 `tu_hoi`, 4 `hoi_sau` |
| `xin_vi_du_dien_giai` | 7 | **2,3%** | 6 `hoi_sau` (nối tiếp khi chưa hiểu), 1 `tu_hoi` |
| `ho_tro_khoa_hoc_app` | 6 | **2,0%** | 5 `tu_hoi`, 1 `hoi_sau` |

### Tách theo khoá (K4 `3A/3B` vs K5 `AI20K`) — phát hiện quan trọng
- **K4 (`n = 72` tin, tháng 9–10):** tới **48,6%** (`35/72`) là Mức 0 (`coc_loc` 22,2% + `ngoai_bai` 26,4%); `bam_nut` chỉ `4,2%` và `neu_y_rieng` chỉ `1,4%`.
- **K5 (`n = 228` tin, tháng 11):** Mức 0 giảm gần 5 lần còn **10,5%** (`24/228`), `neu_y_rieng` tăng gấp **3,8×** (`5,3%`), nhưng **`bam_nut` chiếm tới 45,2%** (`103/228`) — cho thấy nút bôi đen/câu gợi ý slide đã thay thế phần lớn nhu cầu tự gõ câu hỏi cơ bản ở K5.

## 5. Kiểm lại giả thuyết Chặng 2 & Quyết định thẻ KPI Trợ giảng AI

- **Kiểm lại Giả thuyết H2 (Tương tác AI → Hoàn thành video):** Gắn mức ICAP cao nhất của từng người học xuất hiện trong mẫu 300 với tỷ lệ hoàn thành video (≥ 80% unique) của chính họ cho thấy:
  - **Mức 0 (chỉ `coc_loc`/`ngoai_bai`, `n = 16`):** hoàn thành video thấp nhất (**37,9%**, TB `3,44` video/người).
  - **Mức 2 (`tu_hoi`, `n = 26`):** **48,3%** (TB `7,27` video/người).
  - **Mức 3–4 (`hoi_sau` / `neu_y_rieng`, `n = 29`):** **60,3%** (TB `9,93` video/người) — vượt rõ rệt Mức 2 và Mức 0!
  - **Mức 1 (`bam_nut` / `dap_ngan`, `n = 38`):** **66,9%** (TB `12,87` video/người) — tiếp tục xác nhận hiệu ứng thiên lệch chọn lọc (xem càng nhiều video càng gặp nhiều nút slide/quiz) nhưng đồng thời chứng minh trong nhóm tự viết, người **đào sâu/kiến tạo** có mức hoàn thành video cao hơn hẳn người chỉ hỏi sơ qua hoặc nhắn cộc lốc.
- **Quyết định cho thẻ KPI "Dùng trợ giảng AI" trên Dashboard:**
  - **KHÔNG tính `coc_loc` + `ngoai_bai` (`19,7%`)** vào lượt dùng Trợ giảng AI vì không mang nhu cầu học tập.
  - **KHÔNG gộp `bam_nut` (`35,3%` gồm nút app & nghi chép slide)** vào chỉ số *"chủ động dùng AI"* — chỉ tách theo dõi riêng như kênh ma sát thấp / chỉ số canh chừng.
  - Thẻ KPI Phần A giữ định nghĩa **người học tự viết (`29,6%` = 174/587 từ 07/10)** và bổ sung ngay số chất lượng từ Chặng 3: chỉ **37,3%** tin đạt mức chủ động trở lên (`tu_hoi` + `hoi_sau` + `neu_y_rieng`) và **14,0%** thực sự đào sâu/kiến tạo (`hoi_sau` + `neu_y_rieng`).
  - Đã đưa biểu đồ **B3 · Mức chủ động & Nhu cầu chat AI (Chặng 3, n = 300)** lên [`../dashboard/dashboard.png`](../dashboard/dashboard.png) và [`../dashboard/dashboard.html`](../dashboard/dashboard.html).
