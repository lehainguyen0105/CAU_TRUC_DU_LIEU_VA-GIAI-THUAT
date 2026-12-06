"""Nghiệp vụ danh sách đơn đặt thuốc online trong ngày của Pharmacity.

Mỗi đơn là một list [mã đơn, trạng thái "MOI" hoặc "HUY", số tiền]. Các thao tác dọn danh sách làm TẠI CHỖ
(sửa chính list, không tạo list mới), trong MỘT lượt duyệt, không gọi pop/remove/insert trong vòng lặp.
"""

SAMPLE = [
    ["PC1001", "MOI", 120000], ["PC1002", "HUY", 45000], ["PC1003", "MOI", 89000], ["PC1003", "MOI", 89000],
    ["PC1004", "HUY", 230000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1005", "MOI", 56000], ["PC1006", "MOI", 310000],
]


def make_orders():
    """Có sẵn. Trả về bản sao danh sách mẫu (có đơn hủy và đơn bị gửi trùng liền nhau)."""
    return [o[:] for o in SAMPLE]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def normalize_code(code):
    """Chuẩn hóa và kiểm tra định dạng mã đơn PC + 4 chữ số."""
    if not isinstance(code, str):
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    clean = code.strip().upper()
    if len(clean) != 6 or not clean.startswith("PC") or not clean[2:].isdigit():
        raise ValueError("Mã đơn phải có dạng PC và 4 chữ số")
    return clean


def add_order(orders, code, amount_text):
    """Thêm đơn mới trạng thái "MOI" vào cuối và trả về đơn vừa thêm.
    Lỗi: "Mã đơn phải có dạng PC và 4 chữ số", "Số tiền phải là số nguyên dương"."""
    clean_code = normalize_code(code)

    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên dương")
    if isinstance(amount_text, int):
        amount = amount_text
    elif isinstance(amount_text, str):
        text = amount_text.strip()
        if not text.isdigit():
            raise ValueError("Số tiền phải là số nguyên dương")
        amount = int(text)
    else:
        raise ValueError("Số tiền phải là số nguyên dương")

    if amount <= 0:
        raise ValueError("Số tiền phải là số nguyên dương")

    new_order = [clean_code, "MOI", amount]
    orders.append(new_order)
    return new_order


def cancel_order(orders, code):
    """Chuyển mọi đơn có mã code đang "MOI" sang "HUY", trả về số đơn đã hủy; không có đơn nào để hủy báo
    ValueError("Không có đơn <MÃ> đang chờ")."""
    clean_code = normalize_code(code)
    cancelled_count = 0
    for order in orders:
        if order[0] == clean_code and order[1] == "MOI":
            order[1] = "HUY"
            cancelled_count += 1
    if cancelled_count == 0:
        raise ValueError(f"Không có đơn {clean_code} đang chờ")
    return cancelled_count


def compact(orders):
    """Dồn các đơn "MOI" lên đầu, giữ nguyên thứ tự giữa chúng; các đơn "HUY" về cuối (thứ tự giữa chúng không quan trọng).
    Tại chỗ, một lượt. Trả về bộ (số đơn "MOI", số lần gán phần tử vào list)."""
    write_idx = 0
    assign_count = 0
    for read_idx in range(len(orders)):
        if orders[read_idx][1] == "MOI":
            if read_idx != write_idx:
                orders[write_idx], orders[read_idx] = orders[read_idx], orders[write_idx]
                assign_count += 2
            write_idx += 1
    return write_idx, assign_count


def drop_cancelled(orders):
    """Bỏ mọi đơn "HUY" khỏi danh sách (tại chỗ: dồn rồi cắt phần đuôi một lần), trả về số đơn đã bỏ."""
    kept_count, _ = compact(orders)
    dropped_count = len(orders) - kept_count
    del orders[kept_count:]
    return dropped_count


def merge_duplicates(orders):
    """Gộp các đơn liền nhau có cùng mã (hệ thống gửi trùng): giữ đơn đầu tiên của mỗi nhóm liền nhau. Tại chỗ, một lượt.
    Trả về số đơn đã bỏ."""
    n = len(orders)
    if n <= 1:
        return 0

    write_idx = 1
    for read_idx in range(1, n):
        if orders[read_idx][0] != orders[write_idx - 1][0]:
            if read_idx != write_idx:
                orders[write_idx] = orders[read_idx]
            write_idx += 1

    dropped_count = n - write_idx
    del orders[write_idx:]
    return dropped_count


def reverse_in_place(orders):
    """Đảo ngược thứ tự danh sách tại chỗ bằng hai chỉ số đi từ hai đầu vào giữa; không dùng reverse(), [::-1], reversed()."""
    left = 0
    right = len(orders) - 1
    while left < right:
        orders[left], orders[right] = orders[right], orders[left]
        left += 1
        right -= 1