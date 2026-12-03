"""Pha 3b: lấy mẫu 300 tin sạch, seed cố định. Chỉ ghi mã tin (không chép chữ người học)."""
import csv
import random
from collections import Counter
from common import LAB, SEED, clean_chat, read

rows = clean_chat()
hand = {r["ma_tin"] for r in read("hand_label_sheet.csv")}
pool = sorted((r for r in rows if r["ma_tin"] not in hand), key=lambda r: r["ma_tin"])
sample = sorted(random.Random(SEED).sample(pool, 300), key=lambda r: r["ma_tin"])

with open(LAB / "sample-300.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["stt", "ma_tin"])
    for i, r in enumerate(sample, 1):
        w.writerow([i, r["ma_tin"]])

BUTTON = ("giải thích giúp mình đoạn này trong bài giảng:", "Vì sao mình chọn sai câu này?")
def is_button(t):
    return any(t.strip().startswith(b) for b in BUTTON)

def share(rs):
    n = len(rs)
    k = Counter(r["kieu"] for r in rs)
    b = sum(is_button(r["cau_hoc_vien_viet"]) for r in rs)
    return f"n={n} | question {k['question']/n:.1%} reply {k['reply']/n:.1%} mention {k['mention']/n:.1%} | bấm nút {b/n:.1%}"

print("pool  :", share(pool))
print("sample:", share(sample))
