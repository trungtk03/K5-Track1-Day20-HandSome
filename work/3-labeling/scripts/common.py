"""Dùng chung cho Chặng 3: tập tin chat sạch (lọc 80 TK như N1 Chặng 2) và ngữ cảnh mỗi tin."""
import csv
from datetime import datetime, timedelta
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
DATA = ROOT / "data"
LAB = ROOT / "work" / "3-labeling"

LABELS_A = ["coc_loc", "ngoai_bai", "bam_nut", "dap_ngan", "tu_hoi", "hoi_sau", "neu_y_rieng"]
SEED = 42


def read(name):
    with open(DATA / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def excluded_ids():
    d01 = read("01_learners.csv")
    ex = {r["ma_hv"] for r in d01 if r["nhom_lop"] in ("dev", "labcoach-k3", "(không ghi)")}
    return ex | {"HV34D7BF"}  # tài khoản QA/UAT ẩn trong AI20K Level 3-4 (xem Chặng 2, N1)


def clean_chat():
    """2.027 tin trong 05_tutor_chat của 2.035 tài khoản sạch, kèm cột tin_truoc."""
    ex = excluded_ids()
    rows = [r for r in read("05_tutor_chat.csv") if r["ma_hv"] not in ex]
    add_prev_context(rows)
    return rows


def add_prev_context(rows):
    """Tin ngay trước của cùng người, cùng video, cách không quá 45 phút (đúng định nghĩa trên phiếu tay)."""
    fmt = "%Y-%m-%d %H:%M:%S"
    by_key = {}
    for r in sorted(rows, key=lambda r: (r["thoi_diem_vn"], r["ma_tin"])):
        key = (r["ma_hv"], r["video"])
        t = datetime.strptime(r["thoi_diem_vn"], fmt)
        prev = by_key.get(key)
        r["tin_truoc"] = prev[1] if prev and t - prev[0] <= timedelta(minutes=45) else ""
        by_key[key] = (t, r["cau_hoc_vien_viet"])
