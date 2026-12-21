"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""

import re

_TIME_RE = re.compile(r"^(?:[01]\d|2[0-3]):[0-5]\d$")


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def _parse_int_strict(text):
    """Chuyển chuỗi số nguyên sang int; sai định dạng hoặc bool trả None."""
    if isinstance(text, bool):
        return None
    if isinstance(text, int):
        return text
    if not isinstance(text, str):
        return None
    s = text.strip()
    if not s:
        return None
    try:
        return int(s)
    except ValueError:
        return None


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    if not isinstance(text, str):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    cleaned = text.strip()
    if not _TIME_RE.match(cleaned) or not ("08:00" <= cleaned <= "23:59"):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return cleaned


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    target = code.strip().upper() if isinstance(code, str) else ""
    for show in shows:
        if str(show[0]).strip().upper() == target:
            return show
    raise ValueError(f"Không có suất {target}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    code_upper = code.strip().upper() if isinstance(code, str) else ""
    if not code_upper or any(str(s[0]).strip().upper() == code_upper for s in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {code_upper}")

    film_clean = film.strip() if isinstance(film, str) else ""
    if not film_clean:
        raise ValueError("Tên phim không được để trống")

    time_clean = check_time(time_text)

    seats = _parse_int_strict(seats_text)
    if seats is None or not (0 <= seats <= 200):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([code_upper, film_clean, time_clean, seats])
    return code_upper


def _comes_before(a, b, mode):
    """So sánh khóa (giờ, mã) hoặc (-ghế, mã) để xác định a đứng trước b."""
    code_a = str(a[0]).strip().upper()
    code_b = str(b[0]).strip().upper()
    if mode == "gio":
        return (a[2], code_a) < (b[2], code_b)
    if mode == "ghe":
        return (-a[3], code_a) < (-b[3], code_b)
    raise ValueError(f"Chế độ sắp xếp không hợp lệ: {mode}")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    rows = [list(item) for item in shows]
    n = len(rows)
    if n == 0:
        return [], 0
    if n == 1:
        return rows, 1

    passes = 0
    for i in range(n - 1):
        passes += 1
        swapped = False
        for j in range(n - 1 - i):
            if _comes_before(rows[j + 1], rows[j], mode):
                rows[j], rows[j + 1] = rows[j + 1], rows[j]
                swapped = True
        if not swapped:
            break

    return rows, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    qty = _parse_int_strict(qty_text)
    if qty is None or not (1 <= qty <= 10):
        raise ValueError("Số vé phải từ 1 đến 10")

    show = find_show(shows, code)
    code_upper = str(show[0]).strip().upper()
    remaining = show[3]
    if qty > remaining:
        raise ValueError(f"Suất {code_upper} chỉ còn {remaining} ghế")

    show[3] = remaining - qty
    return show[3]