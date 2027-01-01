"""Bảng số đo thời gian của hàm tra cước Viettel: tính tỉ lệ khi kích thước gấp đôi, kết luận độ phức tạp và dự đoán thời gian."""
import math


def make_rows():
    """Có sẵn. Số đo ban đầu: list (số thuê bao n, thời gian ms), n gấp đôi dần."""
    return [(1000, 2.1), (2000, 8.3), (4000, 33.5), (8000, 133.0)]


def show_time(ms):
    """Có sẵn. 850.0 -> "850.0 ms"; 8500.0 -> "8.5 giây"; 150000.0 -> "2.5 phút"."""
    if ms < 1000:
        return "%.1f ms" % ms
    if ms < 60000:
        return "%.1f giây" % (ms / 1000)
    return "%.1f phút" % (ms / 60000)


def parse_measure(text):
    """text dạng "16000 540.5" (n, thời gian ms; phần thập phân được viết dấu phẩy): trả (n, ms). n nguyên từ 1 đến 100000000; ms là số lớn hơn 0 và không quá 3600000."""
    parts = text.strip().split()
    if len(parts) != 2:
        raise ValueError("Số đo gồm kích thước và thời gian (ms)")

    raw_n, raw_ms = parts
    if not raw_n.isdigit() or not 1 <= int(raw_n) <= 100000000:
        raise ValueError("Kích thước phải là số nguyên từ 1 đến 100000000")
    n = int(raw_n)

    norm_ms = raw_ms.replace(",", ".")
    if norm_ms.count(".") > 1 or norm_ms.startswith("-") or norm_ms.startswith("+"):
        raise ValueError("Thời gian phải là số lớn hơn 0 và không quá 3600000")
    try:
        ms = float(norm_ms)
    except ValueError as err:
        raise ValueError("Thời gian phải là số lớn hơn 0 và không quá 3600000") from err

    if not math.isfinite(ms) or ms <= 0 or ms > 3600000:
        raise ValueError("Thời gian phải là số lớn hơn 0 và không quá 3600000")

    return n, ms


def add_measure(rows, text):
    """Thêm một dòng số đo vào cuối rows; bảng đang có dòng thì n mới phải đúng bằng 2 lần n của dòng cuối. Trả dòng đã thêm."""
    n, ms = parse_measure(text)
    if rows:
        expected_n = rows[-1][0] * 2
        if n != expected_n:
            raise ValueError(f"Kích thước phải gấp đôi dòng trước: cần {expected_n}")
    row = (n, ms)
    rows.append(row)
    return row


def ratios(rows):
    """Tỉ lệ thời gian của mỗi dòng so với dòng ngay trước (bảng n dòng cho n - 1 tỉ lệ)."""
    if len(rows) < 2:
        return []
    return [rows[i][1] / rows[i - 1][1] for i in range(1, len(rows))]


def average_ratio(rows):
    """Trung bình cộng các tỉ lệ; bảng dưới 3 dòng thì báo lỗi."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")
    rs = ratios(rows)
    return sum(rs) / len(rs)


def guess(ratio):
    """Kết luận theo tỉ lệ trung bình: dưới 1.5 là "O(1) hoặc O(log n)"; từ 1.5 đến dưới 3 là "O(n) hoặc O(n log n)"; từ 3 đến dưới 6 là "O(n²)"; từ 6 trở lên là "O(n³) hoặc lớn hơn"."""
    if ratio < 1.5:
        return "O(1) hoặc O(log n)"
    if ratio < 3.0:
        return "O(n) hoặc O(n log n)"
    if ratio < 6.0:
        return "O(n²)"
    return "O(n³) hoặc lớn hơn"


def spread(rows):
    """Độ chênh giữa tỉ lệ lớn nhất và tỉ lệ nhỏ nhất; bảng dưới 3 dòng thì báo lỗi như average_ratio."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")
    rs = ratios(rows)
    return max(rs) - min(rs)


def predict(rows, text):
    """Dự đoán thời gian ở kích thước text: phải bằng n của dòng cuối nhân 2, 4, 8, ... (gấp đôi j lần, j từ 1). Trả (n, số lần gấp đôi j, ms dự đoán) với ms = thời gian dòng cuối nhân (tỉ lệ trung bình) mũ j."""
    if len(rows) < 3:
        raise ValueError("Cần ít nhất 3 dòng số đo")

    last_n, last_ms = rows[-1]
    raw = text.strip()
    if not raw.isdigit():
        raise ValueError(f"Kích thước dự đoán phải bằng {last_n} nhân 2, 4, 8, ...")
    target_n = int(raw)

    if target_n <= last_n or target_n % last_n != 0:
        raise ValueError(f"Kích thước dự đoán phải bằng {last_n} nhân 2, 4, 8, ...")

    factor = target_n // last_n
    doubles = 0
    while factor > 1 and factor % 2 == 0:
        factor //= 2
        doubles += 1

    if factor != 1 or doubles < 1:
        raise ValueError(f"Kích thước dự đoán phải bằng {last_n} nhân 2, 4, 8, ...")

    avg = average_ratio(rows)
    predicted_ms = last_ms * (avg ** doubles)
    return target_n, doubles, predicted_ms
