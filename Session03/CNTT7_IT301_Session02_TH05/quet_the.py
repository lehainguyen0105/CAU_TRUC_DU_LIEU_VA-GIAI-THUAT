"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00]. Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi "HH:MM" thành số phút từ 00:00. Sai dạng hoặc ngoài 00:00-23:59 báo
    ValueError("Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59")."""
    err_msg = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    clean_text = text.strip()
    parts = clean_text.split(":")

    if len(parts) != 2 or len(parts[0]) != 2 or len(parts[1]) != 2:
        raise ValueError(err_msg)
    if not (parts[0].isdigit() and parts[1].isdigit()):
        raise ValueError(err_msg)

    hour = int(parts[0])
    minute = int(parts[1])
    if hour > 23 or minute > 59:
        raise ValueError(err_msg)

    return hour * 60 + minute


def latest(logs, k):
    """List k lượt gần nhất, mới nhất trước (ít hơn k thì trả tất cả); không làm đổi logs."""
    result = []
    start_idx = len(logs) - 1
    end_idx = max(-1, len(logs) - 1 - k)
    for idx in range(start_idx, end_idx, -1):
        result.append(logs[idx][:])
    return result


def add_swipe(logs, card, time_text):
    """Ghi lượt quẹt vào cuối nhật ký, trả về lượt mới. Lỗi (nhật ký giữ nguyên):
    "Mã thẻ phải gồm VT và 4 chữ số", thông báo của parse_time,
    "Giờ quẹt không được sớm hơn lượt trước (<HH:MM>)"."""
    clean_card = card.strip().upper()
    if len(clean_card) != 6 or not clean_card.startswith("VT") or not clean_card[2:].isdigit():
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        raise ValueError(f"Giờ quẹt không được sớm hơn lượt trước ({to_text(logs[-1][1])})")

    new_log = [clean_card, minute]
    logs.append(new_log)
    return new_log


def count_card(logs, card):
    """Số lượt quẹt của một thẻ (không phân biệt hoa thường)."""
    clean_card = card.strip().upper()
    count = 0
    for log in logs:
        if log[0].upper() == clean_card:
            count += 1
    return count


def busiest_hour(logs):
    """(giờ đông nhất 0-23, số lượt trong giờ đó); bằng nhau lấy giờ sớm hơn; nhật ký rỗng trả (None, 0).
    Dùng một list 24 bộ đếm: bộ nhớ phụ không tăng theo số lượt."""
    if not logs:
        return None, 0

    counts = [0] * 24
    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    best_hour = 0
    max_count = counts[0]
    for hour in range(1, 24):
        if counts[hour] > max_count:
            max_count = counts[hour]
            best_hour = hour

    return best_hour, max_count


def benchmark(sizes, number=10):
    """Đo bằng timeit trên make_big_logs(n) với từng n trong sizes. Trả về list bộ
    (n, ms một lần count_card(logs, "VT1000"), ms một lần busiest_hour(logs))."""
    results = []
    for n in sizes:
        logs = make_big_logs(n)
        t_card = timeit.timeit(lambda: count_card(logs, "VT1000"), number=number) / number * 1000
        t_hour = timeit.timeit(lambda: busiest_hour(logs), number=number) / number * 1000
        results.append((n, t_card, t_hour))
    return results