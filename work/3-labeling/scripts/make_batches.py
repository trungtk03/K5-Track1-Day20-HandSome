"""Dựng các lô prompt (có chữ người học) vào work/3-labeling/.batches/ (đã gitignore).

python3 make_batches.py --set hand30   --prompt prompt_v1.txt
python3 make_batches.py --set sample300 --prompt prompt_v2.txt --size 50
"""
import argparse
import csv
import json
import re
from common import LAB, clean_chat, read

ap = argparse.ArgumentParser()
ap.add_argument("--set", choices=["hand30", "sample300"], required=True)
ap.add_argument("--prompt", required=True)
ap.add_argument("--size", type=int, default=30)
a = ap.parse_args()

rows = {r["ma_tin"]: r for r in clean_chat()}
if a.set == "hand30":
    ids = [r["ma_tin"] for r in read("hand_label_sheet.csv")]
else:
    with open(LAB / "sample-300.csv", encoding="utf-8") as f:
        ids = [r["ma_tin"] for r in csv.DictReader(f)]


def codebook_b():
    """Lấy bảng nhãn B từ codebook-B.md (cột Nhãn, Định nghĩa, Dễ nhầm)."""
    text = (LAB / "codebook-B.md").read_text(encoding="utf-8")
    out = []
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 5 and cells[0] and cells[0] not in ("Nhãn",) and not set(cells[0]) <= set("-: "):
            out.append(f"- {cells[0]}: {cells[1]} Dễ nhầm: {cells[4]}")
    if not out:
        print("CẢNH BÁO: codebook-B.md chưa có nhãn → nhan_B để trống")
        return "(Bộ B chưa chốt: ghi nhan_B là chua_co)"
    return "\n".join(out)


template = (LAB / "scripts" / a.prompt).read_text(encoding="utf-8").replace("{CODEBOOK_B}", codebook_b())
fields = ["ma_tin", "kieu", "agent_duoc_goi", "dang_lam_bai", "loi_ai_dang_duoc_tra_loi", "tin_truoc", "cau_hoc_vien_viet"]
outdir = LAB / ".batches" / f"{a.set}-{re.sub(r'\W', '', a.prompt.split('.')[0])}"
outdir.mkdir(parents=True, exist_ok=True)
for k in range(0, len(ids), a.size):
    chunk = ids[k:k + a.size]
    batch = "\n".join(json.dumps({f: rows[i][f] for f in fields}, ensure_ascii=False) for i in chunk)
    p = outdir / f"batch_{k // a.size + 1:02d}.txt"
    p.write_text(template.replace("{BATCH}", batch), encoding="utf-8")
print(f"{len(ids)} tin → {outdir} ({-(-len(ids) // a.size)} lô)")
