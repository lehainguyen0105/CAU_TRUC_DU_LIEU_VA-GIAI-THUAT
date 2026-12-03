"""Dọn danh sách đơn GrabFood của nhà hàng tại chỗ."""


def is_cancelled(status):
    """Có sẵn. True nếu trạng thái là đã hủy (không phân biệt hoa thường, bỏ khoảng trắng hai đầu)."""
    return status.strip().upper() == "CANCELLED"


def remove_cancelled(orders):
    """Xóa tại chỗ mọi đơn đã hủy khỏi orders (list các bộ (mã, trạng thái)), giữ thứ tự đơn còn lại; trả về số đơn đã xóa."""
    # Con trỏ ghi lưu vị trí kế tiếp cho đơn hợp lệ, duyệt đúng 1 lần O(n)
    write_idx = 0
    for order in orders:
        if not is_cancelled(order[1]):
            orders[write_idx] = order
            write_idx += 1

    removed_count = len(orders) - write_idx
    # Cắt bỏ phần dư ở đuôi tại chỗ để giữ nguyên đối tượng list ban đầu
    del orders[write_idx:]
    return removed_count


def keep_last(orders, k):
    """Chỉ giữ k đơn mới nhất (cuối list) tại chỗ, theo đúng thứ tự; trả về số đơn đã bỏ."""
    n = len(orders)
    if k >= n:
        return 0
    if k <= 0:
        orders.clear()
        return n

    # Dời k phần tử cuối (từ start đến n - 1) lên đầu list (từ 0 đến k - 1)
    # Vì start = n - k > 0 nên write_idx < start + write_idx, không ghi đè dữ liệu chưa đọc
    start = n - k
    for write_idx in range(k):
        orders[write_idx] = orders[start + write_idx]

    del orders[k:]
    return start


def cleanup_message(orders, k):
    """Dọn đơn đã hủy rồi giữ k đơn mới nhất; trả về dòng thông báo."""
    cancelled_count = remove_cancelled(orders)
    old_count = keep_last(orders, k)
    return f"Đã xóa {cancelled_count} đơn hủy, bỏ {old_count} đơn cũ, còn {len(orders)} đơn."


if __name__ == "__main__":
    orders = [("GF1", "DONE"), ("GF2", "CANCELLED"), ("GF3", " cancelled "), ("GF4", "DONE"),
              ("GF5", "PENDING"), ("GF6", "Cancelled"), ("GF7", "DONE")]
    same = orders
    print("Xóa đơn hủy:", remove_cancelled(orders), "|", orders)
    print("Giữ 3 đơn mới nhất:", keep_last(orders, 3), "|", orders)
    print("Vẫn là cùng một list:", same is orders)
    big = [(f"GF{k}", "CANCELLED" if k % 3 == 0 else "DONE") for k in range(200000)]
    print(cleanup_message(big, 1000), "| đơn đầu:", big[0][0])