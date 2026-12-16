"""
Дүрэм бол КОД — тиймээс дүрмийг ч тестлэнэ (Лекц 8).
Хэмжүүр бүрд дор хаяж: нэг "зөрчил олох ёстой" тест, нэг "цэвэр мөрийг
зөрчил гэж тоолохгүй" тест бич (false positive-оос сэргийлнэ).

Ажиллуулах:  pytest -v
"""
from check_staff import (check_accuracy, check_completeness, check_consistency,
                         check_timeliness, check_uniqueness, check_validity, k_anonymity)

UNITS = {"U01": "Компьютерийн ухааны тэнхим", "U02": "Программ хангамжийн тэнхим"}


def row(**kw):
    """Толины бүх дүрмийг хангасан ЦЭВЭР мөр. Шаардлагатай талбараа kw-ээр дар."""
    base = {
        "staff_id": "S10001", "lastname": "Бат", "firstname": "Болд",
        "unit_id": "U01", "unit_name": "Компьютерийн ухааны тэнхим",
        "job_title": "Багш", "education": "Магистр",
        "email": "bold.b@example.edu", "ext_phone": "1234", "room": "304",
        "hire_date": "2015-09-01", "updated_at": "2026-03-01",
    }
    base.update(kw)
    return base


def rows_of(*dicts):
    return [(n, d) for n, d in enumerate(dicts, start=2)]


def test_u1_exact_duplicate_is_found():
    rows = rows_of(row(), row())
    assert [n for n, _ in check_uniqueness(rows)] == [3]


def test_u1_clean_rows_have_no_duplicates():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх", email="sukh.b@example.edu"))
    assert check_uniqueness(rows) == []


def codes(found):
    """[(мөр, шалтгаан)] → [(мөр, дүрмийн код)]"""
    return [(n, why.split()[0]) for n, why in found]


# ------------------------------------------------------------------ Uniqueness (U2)
def test_u2_same_id_different_person_is_found():
    rows = rows_of(row(), row(firstname="Сүх", email="sukh.b@example.edu"))
    assert codes(check_uniqueness(rows)) == [(3, "U2")]


def test_u2_same_id_same_person_is_not_u2():
    # ижил хүн, өөр талбар (утас) → U2 биш (ижил хүнд нэг ID)
    rows = rows_of(row(), row(ext_phone="5678"))
    assert check_uniqueness(rows) == []


# ------------------------------------------------------------------ Completeness
def test_c1_empty_and_placeholder_required_fields_are_found():
    rows = rows_of(row(email=""), row(email="   "), row(job_title="-"), row(unit_id="0"),
                   row(education="мэдээлэл байхгүй"))
    assert codes(check_completeness(rows)) == [(2, "C1"), (3, "C1"), (4, "C1"), (5, "C1"), (6, "C1")]


def test_c2_placeholder_in_optional_field_incl_latin_v_typo():
    # 'байхгvй' — 'ү'-ийн оронд латин 'v'
    rows = rows_of(row(room="мэдээлэл байхгvй"), row(ext_phone="0"), row(room=" "))
    assert codes(check_completeness(rows)) == [(2, "C2"), (3, "C2"), (4, "C2")]


def test_completeness_clean_and_empty_optional_is_ok():
    # заавал биш талбар бүр хоосон ('') байж болно
    rows = rows_of(row(), row(ext_phone="", room=""))
    assert check_completeness(rows) == []


# ------------------------------------------------------------------ Validity
def test_validity_email_formats_are_found():
    rows = rows_of(row(email="a.b@example"), row(email="a@@example.edu"), row(email="ab.example.edu"),
                   row(email="a@example.edu."), row(email="a@example.edu; b@example.edu"))
    assert codes(check_validity(rows)) == [(2, "V3"), (3, "V3"), (4, "V3"), (5, "V3"), (6, "V2")]


def test_validity_dates_phone_room_are_found():
    rows = rows_of(row(hire_date="2019/03/15"), row(hire_date="2026-13-01"),
                   row(hire_date="2026-09-02"), row(ext_phone="123"), row(room="30"), row(staff_id="S1234"))
    assert codes(check_validity(rows)) == [(2, "V6"), (3, "V6"), (4, "V7"), (5, "V4"), (6, "V5"), (7, "V1")]


def test_validity_clean_and_boundaries_are_not_flagged():
    # hire_date == as-of огноо (2026-09-01) зөвшөөрөгдөнө; room 321а (кирилл а)
    rows = rows_of(row(), row(hire_date="2026-09-01", room="321а"))
    assert check_validity(rows) == []


def test_validity_skips_placeholders():
    # утгагүй утгыг Completeness тоолно — Validity давхар тоолохгүй
    rows = rows_of(row(email=""), row(ext_phone="0"), row(room="-"))
    assert check_validity(rows) == []


# ------------------------------------------------------------------ Consistency
def test_consistency_latin_letters_and_spaces_in_names_are_found():
    # 'Tэмүүлэн' — эхний T нь латин; 'Бат ' — төгсгөлд зай
    rows = rows_of(row(firstname="Tэмүүлэн"), row(lastname="Бат "), row(firstname="Жaргал"))
    assert codes(check_consistency(rows)) == [(2, "K2"), (3, "K1"), (4, "K2")]


def test_consistency_controlled_lists_are_found():
    rows = rows_of(row(education="MSc"), row(education="магистр"), row(education="Магистр "),
                   row(job_title="Багш нар"))
    assert codes(check_consistency(rows)) == [(2, "K4"), (3, "K4"), (4, "K4"), (5, "K3")]


def test_consistency_clean_and_hyphenated_name_is_ok():
    rows = rows_of(row(), row(lastname="Бат-Эрдэнэ", firstname="Өнөрмаа", education="Доктор"))
    assert check_consistency(rows) == []


# ------------------------------------------------------------------ Accuracy
def test_accuracy_unknown_unit_and_name_mismatch_are_found():
    rows = rows_of(row(unit_id="U99"), row(unit_name="Программ хангамжийн тэнхим"))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A1"), (3, "A2")]


def test_accuracy_latin_homoglyph_in_unit_name_is_found():
    # 'Компьютерийн' — 'о' нь латин o
    rows = rows_of(row(unit_name="Кoмпьютерийн ухааны тэнхим"))
    assert codes(check_accuracy(rows, UNITS)) == [(2, "A2")]


def test_accuracy_clean_rows_match_reference():
    rows = rows_of(row(), row(unit_id="U02", unit_name="Программ хангамжийн тэнхим"))
    assert check_accuracy(rows, UNITS) == []


# ------------------------------------------------------------------ Timeliness
def test_t1_stale_record_is_found():
    rows = rows_of(row(updated_at="2024-08-31"), row(updated_at="2019-11-06"))
    assert codes(check_timeliness(rows)) == [(2, "T1"), (3, "T1")]


def test_t1_boundary_2024_09_01_is_not_stale():
    # толь: < 2024-09-01 бол хуучирсан → яг 2024-09-01 хуучирсан биш
    rows = rows_of(row(updated_at="2024-09-01"), row())
    assert check_timeliness(rows) == []


# ------------------------------------------------------------------ k-anonymity
def test_k_anonymity_unique_combination_is_found():
    rows = rows_of(row(), row(staff_id="S10002", firstname="Сүх"), row(staff_id="S10003", job_title="Профессор"))
    assert k_anonymity(rows) == [4]
