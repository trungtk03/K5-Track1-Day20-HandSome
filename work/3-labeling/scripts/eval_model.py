"""Pha 4: chấm nhãn model (bộ A) với nhan_chot. Tách 2 nửa: stt 1–15 (soi lỗi để sửa prompt), 16–30 (đo lại).

python3 eval_model.py ../.private/model_hand30_v1.csv
File model: CSV ma_tin,nhan_A,nhan_B,ly_do_ngan (gộp các lô).
"""
import csv
import sys
from collections import Counter
from common import LAB, LABELS_A

with open(LAB / "hand-labels.csv", encoding="utf-8") as f:
    gold = [r for r in csv.DictReader(f)]
if any(not r["nhan_chot"] for r in gold):
    raise SystemExit("hand-labels.csv chưa đủ nhan_chot")
with open(sys.argv[1], encoding="utf-8-sig") as f:
    pred = {r["ma_tin"].strip(): r for r in csv.DictReader(f)}
missing = [r["ma_tin"] for r in gold if r["ma_tin"] not in pred]
if missing:
    raise SystemExit(f"model thiếu {missing}")


def score(rs):
    ok = sum(pred[r["ma_tin"]]["nhan_A"].strip() == r["nhan_chot"] for r in rs)
    return f"{ok} / {len(rs)} ({ok / len(rs):.1%})"


print("Tổng /30   :", score(gold))
print("stt 1–15   :", score(gold[:15]))
print("stt 16–30  :", score(gold[15:]))

cm = Counter((r["nhan_chot"], pred[r["ma_tin"]]["nhan_A"].strip()) for r in gold)
print("\n| chốt \\ model | " + " | ".join(LABELS_A) + " |\n|---|" + "---|" * len(LABELS_A))
for g in LABELS_A:
    print(f"| {g} | " + " | ".join(str(cm[(g, p)] or "") for p in LABELS_A) + " |")

print("\nTheo từng nhãn chốt (đúng / số tin):")
for g in LABELS_A:
    n = sum(r["nhan_chot"] == g for r in gold)
    if n:
        print(f"  {g}: {cm[(g, g)]}/{n}")

print("\nTin sai:\n| stt | ma_tin | nhãn chốt | model | lý do model |\n|---|---|---|---|---|")
for r in gold:
    p = pred[r["ma_tin"]]
    if p["nhan_A"].strip() != r["nhan_chot"]:
        print(f"| {r['stt']} | {r['ma_tin']} | {r['nhan_chot']} | {p['nhan_A']} | {p.get('ly_do_ngan', '')} |")
