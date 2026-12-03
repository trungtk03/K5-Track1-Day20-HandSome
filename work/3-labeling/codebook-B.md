# Bộ nhãn B · Người học cần gì khi nhắn AI

**Cách lấy 50 tin:** Lọc tài khoản theo đúng quy tắc N1 Chặng 2 (bỏ `dev`, `labcoach-k3`, `(không ghi)` và tài khoản QA/UAT `HV34D7BF` → còn `2.027` tin sạch của `2.035` tài khoản), sắp xếp theo `ma_tin`, rồi lấy ngẫu nhiên 50 tin bằng `random.Random(2026).sample(..., 50)`. Đọc toàn bộ 50 tin kèm ngữ cảnh (`kieu`, `dang_lam_bai`, `tin_truoc`, `loi_ai_dang_duoc_tra_loi`) rồi gom thành **7 nhãn** loại trừ nhau, mỗi nhãn nối tới một hành động sản phẩm cụ thể.

| Nhãn | Định nghĩa (1 câu) | Ví dụ 1 (mã tin) | Ví dụ 2 (mã tin) | Dễ nhầm với nhãn nào, phân biệt thế nào |
|---|---|---|---|---|
| hieu_khai_niem | Hỏi để hiểu định nghĩa, cơ chế hoạt động, điểm khác biệt giữa các khái niệm/thuật ngữ trong bài (kể cả qua câu bôi đen slide). | `T01775` | `T00758` | Dễ nhầm với `xin_vi_du_dien_giai`: nếu người học chỉ hỏi khái niệm là gì/khác nhau ra sao thì gắn `hieu_khai_niem`; chỉ gắn `xin_vi_du_dien_giai` khi họ yêu cầu rõ ví dụ đời thường, cách diễn giải khác hoặc liên hệ bài khác. |
| xin_vi_du_dien_giai | Đã nghe hoặc hỏi nhưng chưa thông, chủ động xin ví dụ đời sống, yêu cầu diễn giải lại theo cách khác dễ hiểu hơn hoặc liên hệ với bài học khác. | `T02138` | `T00884` | Dễ nhầm với `hieu_khai_niem`: `xin_vi_du_dien_giai` nhấn vào nhu cầu *đổi cách giảng / thêm ví dụ / liên hệ chéo bài* (thường là lượt nối tiếp khi chưa hiểu), không phải câu hỏi định nghĩa lần đầu. |
| lam_bai_quiz_lab | Gỡ vướng khi làm câu hỏi trắc nghiệm, bài tập tính toán, bài tình huống hoặc mini lab (hỏi vì sao sai, hỏi dữ liệu/bước làm, xin đáp án). | `T01226` | `T01723` | Dễ nhầm với `hieu_khai_niem`: nếu ngữ cảnh đang làm bài (`dang_lam_bai` khác rỗng) hoặc câu hỏi gắn với một đáp án/tình huống bài tập cụ thể thì gắn `lam_bai_quiz_lab`. |
| tom_tat_dinh_huong | Muốn nắm tổng quan, tóm tắt ý chính của video/buổi học, mục tiêu bài học, hoặc định hướng xem lại đoạn giảng nào. | `T00551` | `T02011` | Dễ nhầm với `hieu_khai_niem`: `tom_tat_dinh_huong` hỏi về *cấu trúc/tổng thể* cả bài hoặc phần lớn bài, không nhắm vào một khái niệm kỹ thuật đơn lẻ. |
| thao_luan_ban_hoc_ai | Trả lời câu hỏi gợi mở, trao đổi ý kiến hoặc phản biện nội dung học với bạn học AI (Ducky, Naveen…) hay chất vấn câu trả lời của trợ giảng. | `T01409` | `T01758` | Dễ nhầm với `khong_phai_nhu_cau_hoc`: nếu tin trả lời bạn học AI vẫn xoay quanh kiến thức bài học thì là `thao_luan_ban_hoc_ai`; nếu tán gẫu, trêu đùa hoặc bảo AI im thì là `khong_phai_nhu_cau_hoc`. |
| ho_tro_khoa_hoc_app | Hỏi hoặc yêu cầu về hành chính lớp học, tài liệu/slide, tài khoản, lịch học hay thao tác kỹ thuật trên ứng dụng. | `T01380` | `T00421` | Dễ nhầm với `khong_phai_nhu_cau_hoc`: `ho_tro_khoa_hoc_app` vẫn phục vụ việc học trong khoá Preclass (xin slide, hỏi sĩ số/lịch lớp), còn `khong_phai_nhu_cau_hoc` hoàn toàn ngoài khoá hoặc thử phá. |
| khong_phai_nhu_cau_hoc | Không mang nhu cầu học tập hay hỗ trợ khoá học: chào hỏi xã giao, gõ ký tự vô nghĩa, tán gẫu chuyện riêng, bảo AI im, hoặc thử tiêm lệnh (prompt injection). | `T00030` | `T01948` | Dễ nhầm với `thao_luan_ban_hoc_ai` khi `kieu = reply`: phải đọc nội dung tin — trả lời trêu/lạc đề/gõ bừa là `khong_phai_nhu_cau_hoc`. |

**Phân bố trên mẫu 50 tin (`seed=2026`) và độ phủ:**
- `hieu_khai_niem`: 20 tin (40%) · `khong_phai_nhu_cau_hoc`: 9 tin (18%) · `lam_bai_quiz_lab`: 7 tin (14%) · `xin_vi_du_dien_giai`: 5 tin (10%) · `tom_tat_dinh_huong`: 4 tin (8%) · `thao_luan_ban_hoc_ai`: 4 tin (8%) · `ho_tro_khoa_hoc_app`: 1 tin (2%).
- **Nhãn "khác" chiếm bao nhiêu % trong 50 tin:** **0% (0 / 50 tin)** — dưới ngưỡng 10%. *(Khi chạy trên tập rộng 300 tin, nếu xuất hiện trường hợp hiếm không khớp 7 nhãn trên có thể gắn `khac`.)*

**Gợi ý hành động sản phẩm tương ứng với từng nhãn (tính hữu ích cho quyết định):**
- `hieu_khai_niem` → Tổng hợp danh sách khái niệm bị hỏi dày nhất theo từng ngày học để chỉnh sửa slide/chèn chú giải ngắn.
- `xin_vi_du_dien_giai` → Tinh chỉnh system prompt của Snoop ưu tiên ví dụ đời thường khác bài giảng và liên kết giữa các ngày học.
- `lam_bai_quiz_lab` → Thiết kế phản hồi gợi ý từng bước ngay trong quiz/lab thay vì để học viên phải bấm "Vì sao sai?" hoặc xin đáp án.
- `tom_tat_dinh_huong` → Đặt thẻ tóm tắt 3 ý chính đầu video để học viên có khung bài trước khi xem (giảm tỷ lệ bỏ ở 5% đầu).
- `thao_luan_ban_hoc_ai` → Giữ và nhân rộng các câu hỏi phản biện chất lượng của Naveen/Ducky, giảm câu chêm lời loãng.
- `ho_tro_khoa_hoc_app` → Thêm nút tải slide và mục FAQ khoá học trong app để giảm các yêu cầu Snoop phải từ chối.
- `khong_phai_nhu_cau_hoc` → Siết bộ lọc prompt injection, tách nhiễu khi tính metric tương tác, và thêm nút bật/tắt bạn học AI cho người muốn tập trung.
