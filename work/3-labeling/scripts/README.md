# Script Chặng 3 (Hoàng)

Chạy từ thư mục `work/3-labeling/scripts/`. Mọi file có chữ người học (lô prompt, output thô của model, nhãn nháp từng người) để trong `../.batches/` hoặc `../.private/`, **đã gitignore**, không đẩy lên repo.

| Pha | Lệnh | Ra file |
|---|---|---|
| 3b | `python3 sample_300.py` | `../sample-300.csv` (chỉ mã tin, seed 42) |
| 2 | `python3 merge_hand.py --p3 ../.private/hoang.csv` (thêm `--p1`, `--p2` nếu Trung/Đức nộp file riêng; bỏ đi thì đọc từ phiếu `data/hand_label_sheet.csv`) | `../hand-labels.csv` + in độ khớp 3 cặp, kappa, tin lệch kèm gợi ý đa số |
| 4 | `python3 make_batches.py --set hand30 --prompt prompt_v1.txt` → cho model gắn, lưu output vào `../.private/model_hand30_v1.csv` → `python3 eval_model.py ../.private/model_hand30_v1.csv` | in số khớp /30, nửa 1–15, nửa 16–30, bảng nhầm lẫn 7×7, danh sách tin sai |
| 4 | Sửa `prompt_v2.txt` chỉ dựa trên lỗi ở stt 1–15, chạy lại như trên với v2, so số khớp trên **stt 16–30** | |
| 5 | `python3 make_batches.py --set sample300 --prompt prompt_v2.txt --size 50` → output gộp vào `../.private/model_300_v2.csv` → `python3 collect_300.py ../.private/model_300_v2.csv` | `../labels.csv` + bảng phân bố nhãn A, B |

File nháp nhãn tay của mỗi người: CSV hai cột `ma_tin,nhan`.
