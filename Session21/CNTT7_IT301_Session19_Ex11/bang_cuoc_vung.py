"""Tính cước theo vùng và khối lượng cho GHN: mỗi vùng một bảng ngưỡng, tra mức bằng bisect."""
from bisect import bisect_left

TABLES = {
    "nội thành": ([500, 1000, 2000, 5000], [22000, 27000, 33000, 45000, 60000]),
    "ngoại thành": ([500, 1000, 3000], [30000, 35000, 42000, 65000]),
    "liên tỉnh": ([500, 1000, 2000, 3000, 5000], [32000, 37000, 45000, 52000, 68000, 90000]),
}

# Bộ nhớ đệm kết quả kiểm tra bảng theo (id(limits), id(fees)) để tránh kiểm tra lại mỗi đơn.
_TABLE_ERROR_CACHE = {}


def normalize(text):
    """Có sẵn. Bỏ khoảng trắng hai đầu, đổi sang chữ thường."""
    return text.strip().lower()


def table_error(limits, fees):
    """None nếu bảng hợp lệ (ngưỡng dương, tăng ngặt; số mức cước = số ngưỡng + 1), ngược lại chuỗi lý do."""
    # Kiểm tra 1: số mức cước phải bằng len(limits) + 1.
    if len(fees) != len(limits) + 1:
        return "số mức cước phải nhiều hơn số ngưỡng một"

    # Kiểm tra 2: ngưỡng phải dương và tăng ngặt.
    prev = 0
    for limit in limits:
        if isinstance(limit, bool) or not isinstance(limit, (int, float)) or limit <= prev:
            return "ngưỡng phải dương và tăng dần"
        prev = limit

    return None


def _cached_table_error(limits, fees):
    key = (id(limits), id(fees))
    if key not in _TABLE_ERROR_CACHE:
        _TABLE_ERROR_CACHE[key] = table_error(limits, fees)
    return _TABLE_ERROR_CACHE[key]


def quote(zone, weight, tables):
    """Cước (đồng) của một kiện theo vùng và khối lượng (gam); dữ liệu sai trả chuỗi thông báo."""
    norm_zone = normalize(zone)
    if norm_zone not in tables:
        return f"Vùng không hợp lệ: {zone}"

    if isinstance(weight, bool) or not isinstance(weight, (int, float)) or weight <= 0:
        return f"Khối lượng không hợp lệ: {weight}"

    limits, fees = tables[norm_zone]
    # Kiểm tra bảng trước khi tra để không bao giờ trả số từ bảng lỗi.
    err = _cached_table_error(limits, fees)
    if err is not None:
        return f"Bảng cước lỗi ({norm_zone}): {err}"

    # Dùng bisect_left vì quy tắc "đến X g" gồm cả ngưỡng X (vd: 500 -> idx 0, 501 -> idx 1).
    idx = bisect_left(limits, weight)
    return fees[idx]


def quote_many(orders, tables):
    """Dòng cước của từng đơn (mã, vùng, gam) và dòng tổng; đơn lỗi in lý do, không cộng vào tổng."""
    lines = []
    total = 0

    for code, zone, weight in orders:
        norm_zone = normalize(zone)
        result = quote(zone, weight, tables)
        if isinstance(result, str):
            lines.append(f"{code} | lỗi: {result}")
        else:
            lines.append(f"{code} | {norm_zone} | {weight} g | {result}")
            total += result

    lines.append(f"Tổng cước: {total}")
    return lines


if __name__ == "__main__":
    orders = [("GH101", "Nội thành", 500), ("GH102", " ngoại thành ", 3000), ("GH103", "liên tỉnh", 3001),
              ("GH104", "LIÊN TỈNH", 120), ("GH105", "hải đảo", 800), ("GH106", "nội thành", 0)]
    for line in quote_many(orders, TABLES):
        print(line)
    broken = {"nội thành": ([500, 500, 2000], [22000, 27000, 33000, 45000])}
    print(quote("nội thành", 700, broken))
    print(quote("nội thành", 700, {"nội thành": ([500, 1000], [22000, 27000])}))