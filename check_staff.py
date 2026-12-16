#!/usr/bin/env python3
"""
Лаб 14, Ажил 5: өгөгдлийн чанарын дүрэмд суурилсан шалгалт.

Ажиллуулах:  python3 check_staff.py staff.csv units.csv
Спецификаци: DATA_DICTIONARY.md

Функц бүр [(мөрийн_дугаар, шалтгаан), ...] жагсаалт буцаана.
Шалтгаан нь богино дүрмийн код байна (жишээ: "U1" эсвэл "U1 яг ижил мөр").
Нэг мөр нэг хэмжүүрт хэд хэдэн шалтгаантай байж болно. ДҮГНЭЛТ хэсэгт мөрийг
нэг л удаа тоолно.

Зөвхөн Python стандарт сан хэрэглэхэд хангалттай (csv, re, datetime, collections).
"""
import csv
import re
import sys
from collections import Counter
from datetime import date, datetime

AS_OF = date(2026, 9, 1)


def load(path):
    """CSV-г [(мөрийн_дугаар, dict), ...] болгоно. Толгой = 1-р мөр."""
    with open(path, encoding="utf-8", newline="") as f:
        return [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]


# ------------------------------------------------------------------ Туслах
REQUIRED = ("staff_id", "lastname", "firstname", "unit_id", "unit_name", "job_title",
            "education", "email", "hire_date", "updated_at")
OPTIONAL = ("ext_phone", "room")
JOB_TITLES = {"Профессор", "Дэд профессор", "Ахлах багш", "Багш", "Туслах багш", "Мэргэжилтэн",
              "Ахлах мэргэжилтэн", "Нягтлан бодогч", "Номын санч", "Инженер", "Менежер"}
EDUCATION = {"Бакалавр", "Магистр", "Доктор"}
STALE_BEFORE = date(2024, 9, 1)          # толь: < 2024-09-01 бол хуучирсан

CYR = "А-Яа-яЁёӨөҮү"
NAME_RE = re.compile(rf"^[{CYR}]+(-[{CYR}]+)*$")                 # кирилл, зураас зөвшөөрнө
EMAIL_RE = re.compile(r"^[^@\s,;]+@[^@\s,;]+\.[A-Za-z]{2,}$")  # локал@домэйн.tld
MULTI_EMAIL_RE = re.compile(r"@.*[,;\s].*@")                     # нэг нүдэнд 2+ хаяг
STAFF_ID_RE = re.compile(r"^S\d{5}$")
PHONE_RE = re.compile(r"^\d{4}$")
ROOM_RE = re.compile(r"^\d{3}[а-яёөү]?$")                        # 304, 321а
# 'мэдээлэл байхгүй' — 'ү'-г латин 'v'-ээр буруу бичсэн хувилбарыг ч барина
NO_INFO_RE = re.compile(r"^мэдээлэл\s+байхг[үv]й$", re.IGNORECASE)


def is_placeholder(value):
    """Толины «Дутуу утгын тухай тохиролцоо»: хоосон, зөвхөн зай, '-', '0', 'мэдээлэл байхгүй'."""
    v = (value or "").strip()
    return v in ("", "-", "0") or bool(NO_INFO_RE.match(v))


def parse_date(value):
    try:
        return datetime.strptime(value, "%Y-%m-%d").date()
    except ValueError:
        return None


# ------------------------------------------------------------------ Uniqueness
def check_uniqueness(rows):
    found = []
    seen = set()
    for n, r in rows:
        key = tuple(r.values())
        if key in seen:
            found.append((n, "U1 яг ижил мөр"))
        seen.add(key)
    # U2: нэг staff_id өөр овог/нэртэй хүнд олгогдсон бол доод мөр нь зөрчил
    owner = {}
    for n, r in rows:
        sid, person = r["staff_id"], (r["lastname"].strip(), r["firstname"].strip())
        if sid in owner and owner[sid][1] != person:
            found.append((n, f"U2 {sid} мөр {owner[sid][0]}-д өөр хүнд олгогдсон"))
        owner.setdefault(sid, (n, person))
    return found


# ------------------------------------------------------------------ Completeness
def check_completeness(rows):
    found = []
    for n, r in rows:
        for f in REQUIRED:
            if is_placeholder(r[f]):
                found.append((n, f"C1 {f} заавал талбар утгагүй ({r[f]!r})"))
        for f in OPTIONAL:
            # заавал биш талбар хоосон байж болно; харин орлуулагч бичсэн бол утгагүй утга
            if r[f] != "" and is_placeholder(r[f]):
                found.append((n, f"C2 {f} орлуулагч утга ({r[f]!r})"))
    return found


# ------------------------------------------------------------------ Validity
def check_validity(rows):
    """Формат шалгалтыг зөвхөн утга байгаа үед (орлуулагч биш) хийнэ."""
    found = []
    for n, r in rows:
        if not is_placeholder(r["staff_id"]) and not STAFF_ID_RE.match(r["staff_id"]):
            found.append((n, f"V1 staff_id формат ({r['staff_id']!r})"))
        email = r["email"]
        if not is_placeholder(email):
            if MULTI_EMAIL_RE.search(email):
                found.append((n, f"V2 нэг нүдэнд олон email ({email!r})"))
            elif not EMAIL_RE.match(email):
                found.append((n, f"V3 email формат ({email!r})"))
        if r["ext_phone"] != "" and not is_placeholder(r["ext_phone"]) \
                and not PHONE_RE.match(r["ext_phone"]):
            found.append((n, f"V4 ext_phone 4 орон биш ({r['ext_phone']!r})"))
        if r["room"] != "" and not is_placeholder(r["room"]) and not ROOM_RE.match(r["room"]):
            found.append((n, f"V5 room формат ({r['room']!r})"))
        if not is_placeholder(r["hire_date"]):
            d = parse_date(r["hire_date"])
            if d is None:
                found.append((n, f"V6 hire_date YYYY-MM-DD биш/буруу огноо ({r['hire_date']!r})"))
            elif d > AS_OF:
                found.append((n, f"V7 hire_date as-of огнооноос хойш ({r['hire_date']})"))
        if not is_placeholder(r["updated_at"]) and parse_date(r["updated_at"]) is None:
            found.append((n, f"V8 updated_at YYYY-MM-DD биш ({r['updated_at']!r})"))
    return found


# ------------------------------------------------------------------ Consistency
def check_consistency(rows):
    found = []
    for n, r in rows:
        for f in ("lastname", "firstname"):
            v = r[f]
            if is_placeholder(v):
                continue
            if v != v.strip() or "  " in v:
                found.append((n, f"K1 {f} илүү зай ({v!r})"))
            if not NAME_RE.match(v.strip()):
                bad = "".join(sorted({c for c in v.strip() if not re.match(rf"[{CYR}-]", c)}))
                found.append((n, f"K2 {f} кирилл бус тэмдэгт {bad!r} ({v!r})"))
        if not is_placeholder(r["job_title"]) and r["job_title"] not in JOB_TITLES:
            found.append((n, f"K3 job_title жагсаалтаас гадуур ({r['job_title']!r})"))
        if not is_placeholder(r["education"]) and r["education"] not in EDUCATION:
            found.append((n, f"K4 education жагсаалтаас гадуур ({r['education']!r})"))
    return found


# ------------------------------------------------------------------ Accuracy
def check_accuracy(rows, units):
    found = []
    for n, r in rows:
        uid = r["unit_id"]
        if is_placeholder(uid):
            continue
        if uid not in units:
            found.append((n, f"A1 unit_id лавлахад алга ({uid!r})"))
        elif not is_placeholder(r["unit_name"]) and r["unit_name"] != units[uid]:
            found.append((n, f"A2 unit_name {uid}-ийн нэртэй таарахгүй "
                             f"({r['unit_name']!r} ≠ {units[uid]!r})"))
    return found


# ------------------------------------------------------------------ Timeliness
def check_timeliness(rows):
    found = []
    for n, r in rows:
        d = parse_date(r["updated_at"])
        if d is not None and d < STALE_BEFORE:
            found.append((n, f"T1 updated_at хуучирсан ({r['updated_at']} < {STALE_BEFORE})"))
    return found


# ------------------------------------------------------------------ De-identification
def k_anonymity(rows, qi=("unit_id", "job_title", "education")):
    """Хагас таниулагч (qi) хослол нь ГАНЦХАН мөрт таарч буй (k=1) мөрийн дугаарууд."""
    combo = Counter(tuple(r[q] for q in qi) for _, r in rows)
    return [n for n, r in rows if combo[tuple(r[q] for q in qi)] == 1]


# ======================================================== өөрчлөх шаардлагагүй
DIMENSIONS = [
    ("Uniqueness", check_uniqueness), ("Completeness", check_completeness),
    ("Validity", check_validity), ("Consistency", check_consistency),
    ("Accuracy", check_accuracy), ("Timeliness", check_timeliness),
]


def run(staff_path, units_path):
    rows = load(staff_path)
    units = {r["unit_id"]: r["unit_name"] for _, r in load(units_path)}
    total, summary = len(rows), {}
    for dim, fn in DIMENSIONS:
        found = fn(rows, units) if dim == "Accuracy" else fn(rows)
        print(f"\n== {dim} ==")
        for n, why in found:
            print(f"  Мөр {n}: {why}")
        summary[dim] = len({n for n, _ in found})
    print(f"\nДҮГНЭЛТ (нийт {total} мөр)")
    print(f"{'Хэмжүүр':<14}{'Зөрчилтэй мөр':>15}{'Оноо':>9}")
    for dim, _ in DIMENSIONS:
        b = summary[dim]
        print(f"{dim:<14}{b:>15}{100 * (total - b) / total:>8.1f}%")
    print(f"\nk-anonymity (unit_id, job_title, education): ганц таарах (k=1) мөр — {len(k_anonymity(rows))}")
    return summary


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit("Хэрэглээ: python3 check_staff.py staff.csv units.csv")
    run(sys.argv[1], sys.argv[2])
