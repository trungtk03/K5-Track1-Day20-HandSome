"""Pha 2: gộp nhãn tay của 3 người, tính độ khớp người–người, gợi ý nhãn đa số.

Mỗi người nộp 1 file CSV riêng (ngoài repo hoặc trong .private/) có cột ma_tin và nhan.
Nếu Trung/Đức điền thẳng phiếu data/hand_label_sheet.csv thì bỏ --p1/--p2, script đọc từ phiếu.

python3 merge_hand.py --p3 ../.private/hoang.csv [--p1 trung.csv --p2 duc.csv]
Giữ nguyên nhan_chot, ghi_chu đã có trong hand-labels.csv.
"""
import argparse
import csv
from collections import Counter
from itertools import combinations
from common import LAB, LABELS_A, read

ap = argparse.ArgumentParser()
for p in ("p1", "p2", "p3"):
    ap.add_argument(f"--{p}")
a = ap.parse_args()

sheet = read("hand_label_sheet.csv")
order = [(r["stt"], r["ma_tin"]) for r in sheet]


def load(path, col_from_sheet):
    if path:
        with open(path, encoding="utf-8-sig") as f:
            d = {r["ma_tin"].strip(): r["nhan"].strip() for r in csv.DictReader(f)}
    else:
        d = {r["ma_tin"]: r[col_from_sheet].strip() for r in sheet}
    return d


people = {"nhan_nguoi_1": load(a.p1, "nhan_nguoi_1"), "nhan_nguoi_2": load(a.p2, "nhan_nguoi_2"),
          "nhan_nguoi_3": load(a.p3, None) if a.p3 else {}}

out_path = LAB / "hand-labels.csv"
with open(out_path, encoding="utf-8") as f:
    old = {r["ma_tin"]: r for r in csv.DictReader(f)}

for name, d in people.items():
    bad = {m: v for m, v in d.items() if v and v not in LABELS_A}
    missing = [m for _, m in order if not d.get(m)]
    if bad:
        raise SystemExit(f"{name}: nhãn lạ {bad}")
    if missing:
        print(f"CẢNH BÁO {name}: thiếu {len(missing)}/30 nhãn")

cols = ["stt", "ma_tin", "nhan_nguoi_1", "nhan_nguoi_2", "nhan_nguoi_3", "nhan_chot", "ghi_chu"]
with open(out_path, "w", encoding="utf-8", newline="") as f:
    w = csv.DictWriter(f, cols)
    w.writeheader()
    for stt, m in order:
        w.writerow({"stt": stt, "ma_tin": m, **{k: people[k].get(m, "") for k in people},
                    "nhan_chot": old.get(m, {}).get("nhan_chot", ""), "ghi_chu": old.get(m, {}).get("ghi_chu", "")})


def kappa(x, y):
    n = len(x)
    po = sum(i == j for i, j in zip(x, y)) / n
    cx, cy = Counter(x), Counter(y)
    pe = sum(cx[l] * cy[l] for l in LABELS_A) / n / n
    return po, (po - pe) / (1 - pe) if pe < 1 else 1.0


names = {"nhan_nguoi_1": "Trung", "nhan_nguoi_2": "Đức", "nhan_nguoi_3": "Hoàng"}
print("\n| Cặp | Khớp / 30 | % | Cohen's kappa |\n|---|---|---|---|")
for p, q in combinations(people, 2):
    ids = [m for _, m in order if people[p].get(m) and people[q].get(m)]
    if not ids:
        continue
    x, y = [people[p][m] for m in ids], [people[q][m] for m in ids]
    po, k = kappa(x, y)
    print(f"| {names[p]} – {names[q]} | {round(po * len(ids))} / {len(ids)} | {po:.1%} | {k:.2f} |")

print("\nTin lệch (gợi ý đa số để bàn rồi chốt):\n| stt | ma_tin | Trung | Đức | Hoàng | Đa số |\n|---|---|---|---|---|---|")
pair_conf = Counter()
unanimous = 0
for stt, m in order:
    labs = [people[k].get(m, "") for k in people]
    given = [l for l in labs if l]
    if len(set(given)) <= 1:
        unanimous += 1
        continue
    top, c = Counter(given).most_common(1)[0]
    for u, v in combinations(sorted(set(given)), 2):
        pair_conf[(u, v)] += 1
    print(f"| {stt} | {m} | {' | '.join(labs)} | {top if c >= 2 else '(không có đa số)'} |")
print(f"\nCả ba giống nhau: {unanimous}/30")
print("Cặp nhãn hay bị lẫn:", ", ".join(f"{u}↔{v}: {n}" for (u, v), n in pair_conf.most_common(5)))
