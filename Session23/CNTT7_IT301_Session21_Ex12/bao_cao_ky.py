"""Báo cáo doanh thu theo tuần và so sánh với kỳ liền trước cho chủ khách sạn trên iVIVU: mảng cộng dồn."""


def build_prefix(revenue):
    """Mảng cộng dồn dài len(revenue) + 1: prefix[0] = 0, prefix[k] = tổng doanh thu k ngày đầu."""
    prefix = [0]
    running_total = 0
    for amount in revenue:
        running_total += amount
        prefix.append(running_total)
    return prefix


def period_total(prefix, first_day, last_day):
    """Tổng từ ngày first_day đến hết ngày last_day (ngày đếm từ 1); khoảng sai báo ValueError("khoảng ngày không hợp lệ")."""
    num_days = len(prefix) - 1
    if not (1 <= first_day <= last_day <= num_days):
        raise ValueError("khoảng ngày không hợp lệ")
    # Đổi từ ngày đếm từ 1 sang chỉ số 0-based: đoạn [first_day - 1 : last_day].
    return prefix[last_day] - prefix[first_day - 1]


def week_totals(prefix):
    """List tổng doanh thu từng tuần 7 ngày kể từ ngày 1; tuần cuối có thể ít hơn 7 ngày."""
    num_days = len(prefix) - 1
    totals = []
    start_day = 1
    while start_day <= num_days:
        end_day = min(start_day + 6, num_days)
        totals.append(period_total(prefix, start_day, end_day))
        start_day += 7
    return totals


def growth(prefix, first_day, last_day):
    """Trả (tổng kỳ này, tổng kỳ liền trước cùng số ngày, chênh lệch); kỳ trước không nằm trọn trong sổ thì trả (tổng kỳ này, None, None)."""
    current_total = period_total(prefix, first_day, last_day)
    span = last_day - first_day + 1
    prev_end = first_day - 1
    prev_start = first_day - span
    # Kỳ trước phải bắt đầu từ ngày 1 trở đi mới nằm trọn trong sổ.
    if prev_start < 1:
        return current_total, None, None
    prev_total = period_total(prefix, prev_start, prev_end)
    return current_total, prev_total, current_total - prev_total


def period_line(prefix, first_day, last_day):
    """Dòng báo cáo của một kỳ; khoảng sai thì ghi "khoảng ngày không hợp lệ" thay vì dừng chương trình."""
    try:
        current_total, prev_total, diff = growth(prefix, first_day, last_day)
    except ValueError:
        return f"Ngày {first_day} đến {last_day}: khoảng ngày không hợp lệ"
    if prev_total is None:
        return f"Ngày {first_day} đến {last_day}: {current_total} triệu, chưa đủ dữ liệu kỳ trước"
    return (
        f"Ngày {first_day} đến {last_day}: {current_total} triệu, "
        f"kỳ trước {prev_total}, chênh {diff:+d}"
    )


def report(revenue, periods):
    """Dòng đầu là tổng từng tuần, sau đó mỗi kỳ một dòng; mảng cộng dồn chỉ dựng một lần."""
    prefix = build_prefix(revenue)
    num_days = len(prefix) - 1
    if num_days == 0:
        header = "Chưa có doanh thu"
    else:
        weeks = week_totals(prefix)
        header = " | ".join(f"Tuần {idx}: {total}" for idx, total in enumerate(weeks, start=1))

    lines = [header]
    for first_day, last_day in periods:
        lines.append(period_line(prefix, first_day, last_day))
    return lines


if __name__ == "__main__":
    revenue = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63, 70, 88, 91, 52, 44, 58]
    for line in report(revenue, [(8, 14), (4, 6), (15, 16), (3, 5), (1, 16), (5, 3), (10, 17), (0, 4)]):
        print(line)
    print(report([], [(1, 1)]))