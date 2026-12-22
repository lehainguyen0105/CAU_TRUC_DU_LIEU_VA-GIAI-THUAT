"""Hợp nhất nhật ký giao dịch vé từ hai máy chủ FUTA."""


def merge_logs(log_a, log_b):
    """Trộn hai nhật ký đã xếp theo thời điểm; cùng thời điểm thì bản ghi máy chủ A trước; bỏ bản ghi trùng mã giao dịch. Trả (list mới, số bản bỏ)."""
    merged = []
    seen_tx = set()
    dropped = 0

    i = 0
    j = 0
    len_a = len(log_a)
    len_b = len(log_b)

    def _push(entry):
        nonlocal dropped
        tx_code = entry[1]
        # Bỏ trùng toàn cục bằng set để xử lý cả bản ghi trùng lệch nhịp giữa hai máy chủ.
        if tx_code in seen_tx:
            dropped += 1
            return
        seen_tx.add(tx_code)
        merged.append(entry)

    while i < len_a and j < len_b:
        # Ưu tiên máy chủ A khi bằng thời điểm (<=) để giữ thứ tự ổn định.
        if log_a[i][0] <= log_b[j][0]:
            _push(log_a[i])
            i += 1
        else:
            _push(log_b[j])
            j += 1

    while i < len_a:
        _push(log_a[i])
        i += 1

    while j < len_b:
        _push(log_b[j])
        j += 1

    return merged, dropped


def valid_tickets(log):
    """Duyệt nhật ký đã hợp nhất; trả (list mã vé còn hiệu lực theo thứ tự bán, list cảnh báo)."""
    active_list = []
    active_set = set()
    warnings = []

    for timestamp, tx_code, tx_type, ticket_code in log:
        if tx_type == "bán":
            if ticket_code in active_set:
                warnings.append(f"{timestamp} {tx_code}: vé {ticket_code} đã bán")
            else:
                active_set.add(ticket_code)
                active_list.append(ticket_code)
        elif tx_type == "hủy":
            if ticket_code not in active_set:
                warnings.append(f"{timestamp} {tx_code}: hủy vé {ticket_code} chưa bán")
            else:
                active_set.remove(ticket_code)
                active_list.remove(ticket_code)
        else:
            warnings.append(f"{timestamp} {tx_code}: loại giao dịch lạ {tx_type}")

    return active_list, warnings


def report(log_a, log_b):
    """Các dòng báo cáo cuối ngày."""
    merged, dropped = merge_logs(log_a, log_b)
    active_list, warnings = valid_tickets(merged)

    lines = [
        f"Giao dịch: {len(merged)} | Bỏ trùng: {dropped} | Vé còn hiệu lực: {len(active_list)}"
    ]
    for warning in warnings:
        lines.append(f"Cảnh báo {warning}")
    return lines


if __name__ == "__main__":
    log_a = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G02", "bán", "V102"),
             ("07:02:00", "G04", "hủy", "V101"), ("07:05:30", "G06", "hủy", "V109")]
    log_b = [("07:00:05", "G01", "bán", "V101"), ("07:00:09", "G03", "bán", "V103"),
             ("07:02:00", "G04", "hủy", "V101"), ("07:03:10", "G05", "bán", "V102"), ("07:07:00", "G07", "đổi", "V103")]
    merged, dropped = merge_logs(log_a, log_b)
    print("Thứ tự:", ", ".join(r[1] for r in merged), "| bỏ", dropped)
    print("\n".join(report(log_a, log_b)))
    print(report([], []))