"""Thứ tự lấy hàng cho kho Lazada theo mức ưu tiên và giờ đặt."""

LABELS = ["Hỏa tốc", "Nhanh", "Tiêu chuẩn"]
_RANK_MAP = {name.lower(): idx for idx, name in enumerate(LABELS)}


def priority_rank(label):
    """Hạng của mức ưu tiên (0 = Hỏa tốc, 1 = Nhanh, 2 = Tiêu chuẩn), không phân biệt hoa thường và khoảng trắng; sai thì -1."""
    if not isinstance(label, str):
        return -1
    return _RANK_MAP.get(label.strip().lower(), -1)


def time_to_minutes(text):
    """Đổi "HH:MM" (00:00 đến 23:59) ra số phút từ 0 giờ; sai dạng thì -1."""
    if not isinstance(text, str) or len(text) != 5 or text[2] != ":":
        return -1
    hh_str, mm_str = text[:2], text[3:]
    if not (hh_str.isdigit() and mm_str.isdigit()):
        return -1
    hh = int(hh_str)
    mm = int(mm_str)
    if not (0 <= hh <= 23 and 0 <= mm <= 59):
        return -1
    return hh * 60 + mm


def dispatch_order(orders):
    """Các dòng thứ tự lấy hàng: đơn hợp lệ đã xếp, rồi các dòng "Bỏ qua ..." theo thứ tự nhận."""
    if not orders:
        return ["Không có đơn"]

    valid = []
    skipped = []

    for code, raw_label, raw_time in orders:
        rank = priority_rank(raw_label)
        if rank == -1:
            skipped.append(f"Bỏ qua {code}: mức ưu tiên '{raw_label}' không hợp lệ")
            continue

        minutes = time_to_minutes(raw_time)
        if minutes == -1:
            skipped.append(f"Bỏ qua {code}: giờ '{raw_time}' không hợp lệ")
            continue

        clean_label = LABELS[rank]
        valid.append((rank, minutes, code, f"{code} | {clean_label} | {raw_time}"))

    valid.sort(key=lambda item: (item[0], item[1], item[2]))
    return [item[3] for item in valid] + skipped


if __name__ == "__main__":
    orders = [("LZ1001", "Tiêu chuẩn", "08:05"), ("LZ1002", "Nhanh", "08:20"),
              ("LZ1003", " hỏa tốc ", "08:40"), ("LZ1004", "Nhanh", "07:55"),
              ("LZ1005", "Siêu tốc", "08:00"), ("LZ1006", "Hỏa tốc", "08:40"),
              ("LZ1007", "Nhanh", "25:10"), ("LZ0999", "Hỏa tốc", "08:40")]
    for line in dispatch_order(orders):
        print(line)
    print(dispatch_order([]))