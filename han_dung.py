"""Quản lý lô thuốc theo hạn dùng ở nhà thuốc Pharmacity."""

import re


def make_lots():
    """Có sẵn. Dữ liệu mẫu."""
    return [["L01", "Paracetamol 500mg", "2027-03-15"],
            ["L02", "Vitamin C", "2026-11-30"],
            ["L03", "Oresol", "2027-01-10"],
            ["L04", "Siro ho", "2026-08-05"]]


def check_date(text):
    date = text.strip()

    if not re.fullmatch(r"[0-9]{4}-[0-9]{2}-[0-9]{2}", date):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    year, month, day = map(int, date.split("-"))

    if not (2020 <= year <= 2040
            and 1 <= month <= 12
            and 1 <= day <= 31):
        raise ValueError("Ngày phải có dạng YYYY-MM-DD hợp lệ")

    return date


def add_lot(lots, code, drug, date_text):
    code = code.strip().upper()
    drug = drug.strip()

    if not code:
        raise ValueError("Mã lô không được để trống")

    for lot in lots:
        if lot[0] == code:
            raise ValueError(f"Mã lô đã có: {code}")

    if not drug:
        raise ValueError("Tên thuốc không được để trống")

    date = check_date(date_text)
    lots.append([code, drug, date])

    return code


def sort_by_expiry(lots):
    # Sao chép từng lô
    a = [lot[:] for lot in lots]

    # Insertion sort theo hạn dùng và mã lô
    for i in range(1, len(a)):
        key = a[i]
        j = i - 1

        while j >= 0 and (a[j][2], a[j][0]) > (key[2], key[0]):
            a[j + 1] = a[j]
            j -= 1

        a[j + 1] = key

    return a


def next_to_sell(lots):
    if not lots:
        raise ValueError("Kho trống")

    min_index = 0

    for i in range(1, len(lots)):
        if (lots[i][2], lots[i][0]) < (
            lots[min_index][2], lots[min_index][0]
        ):
            min_index = i

    return lots.pop(min_index)


def expired(lots, today_text):
    today = check_date(today_text)

    result = [lot for lot in lots if lot[2] < today]

    return sort_by_expiry(result)