"""Pha 5: gộp output model cho 300 tin → labels.csv (chỉ mã tin, nhãn, lý do ngắn của model) + phân bố.

python3 collect_300.py ../.private/model_300_v2.csv
"""
import csv
import sys
from collections import Counter
from common import LAB, LABELS_A

with open(LAB / "sample-300.csv", encoding="utf-8") as f:
    ids = [r["ma_tin"] for r in csv.DictReader(f)]
with open(sys.argv[1], encoding="utf-8-sig") as f:
    pred = {r["ma_tin"].strip(): r for r in csv.DictReader(f)}
missing = [m for m in ids if m not in pred]
bad = [m for m in ids if m in pred and pred[m]["nhan_A"].strip() not in LABELS_A]
if missing or bad:
    raise SystemExit(f"thiếu {missing} · nhãn A lạ {bad}")

with open(LAB / "labels.csv", "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["ma_tin", "nhan_A", "nhan_B", "ly_do_ngan"])
    for m in ids:
        p = pred[m]
        w.writerow([m, p["nhan_A"].strip(), p["nhan_B"].strip(), p.get("ly_do_ngan", "").strip()])

for col in ("nhan_A", "nhan_B"):
    c = Counter(pred[m][col].strip() for m in ids)
    print(f"\n| {col} | Số tin | % (/300) |\n|---|---|---|")
    for k, v in c.most_common():
        print(f"| {k} | {v} | {v / 3:.1f}% |")
