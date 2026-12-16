#!/usr/bin/env python3
"""
Лаб 14, Ажил 4: synthetic хэрэглэгчийн өгөгдлийн чанарын шалгалт.

Ажиллуулах:  python3 check_data.py users.csv
Шалгалт: мөрийн тоо, хоосон талбар (+ илүү талбар), насны муж (0 < age < 120),
         и-мэйлийн формат, и-мэйлийн давхардал.
Мөрийн дугаар: толгой мөр = 1, эхний өгөгдлийн мөр = 2.
"""
import csv
import re
import sys
from collections import defaultdict

EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")

# 1. Аргумент шалгах: python3 check_data.py users.csv → sys.argv = ["check_data.py", "users.csv"]
if len(sys.argv) != 2:
    sys.exit("Хэрэглээ: python3 check_data.py <файл.csv>")
path = sys.argv[1]

# 2. Унших: толгой мөр = 1 тул эхний өгөгдлийн мөр = 2
with open(path, encoding="utf-8", newline="") as f:
    rows = [(n, r) for n, r in enumerate(csv.DictReader(f), start=2)]

# 3. Мөрийн тоо
print(f"Мөрийн тоо: {len(rows)}")

problems = 0

# --- Хоосон талбар (+ илүү талбар) ---
for n, r in rows:
    for key, value in r.items():
        if key is None:               # таслал илүү → DictReader илүүдлийг None түлхүүрт хийнэ
            print(f"Мөр {n}: илүү талбар {value}")
            problems += 1
        elif value is None or value.strip() == "":
            print(f"Мөр {n}: {key} — хоосон")
            problems += 1

# --- Насны муж: 0 < age < 120 ---
for n, r in rows:
    age_text = (r.get("age") or "").strip()
    if age_text == "":
        continue                      # хоосныг дээр мэдээлсэн → давхар бүү тоол
    try:
        age = int(age_text)
    except ValueError:
        print(f"Мөр {n}: age={age_text} — тоо биш")
        problems += 1
        continue
    if not (0 < age < 120):
        print(f"Мөр {n}: age={age} — мужаас гадуур")
        problems += 1

# --- И-мэйлийн формат ---
for n, r in rows:
    email = (r.get("email") or "").strip()
    if email and not EMAIL_RE.match(email):     # хоосныг дээр мэдээлсэн
        print(f"Мөр {n}: email={email} — формат буруу")
        problems += 1

# --- И-мэйлийн давхардал (том/жижиг үсэг ялгахгүй) ---
seen = defaultdict(list)          # email → [мөрийн дугаарууд]
for n, r in rows:
    email = (r.get("email") or "").strip().lower()
    if email:
        seen[email].append(n)
for email, lines in seen.items():
    if len(lines) > 1:
        print(f"Мөр {', '.join(map(str, lines))}: {email} давхардсан")
        problems += 1

# --- Дүгнэлт ---
print(f"Нийт асуудал: {problems}")
sys.exit(1 if problems else 0)
