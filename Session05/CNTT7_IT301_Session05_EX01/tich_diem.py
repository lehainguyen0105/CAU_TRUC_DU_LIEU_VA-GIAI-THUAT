"""Nghiệp vụ thẻ thành viên Highlands Coffee: lịch sử hóa đơn của một hội viên.

Lịch sử là list số tiền các hóa đơn (đồng), cũ trước mới sau. Các hàm tính toán viết bằng ĐỆ QUY, không dùng vòng lặp.
"""

SAMPLE_BILLS = [45000, 120000, 59000, 35000, 210000, 65000]


def make_bills():
    """Có sẵn. Trả về bản sao lịch sử mẫu."""
    return SAMPLE_BILLS[:]


def money(amount):
    """Có sẵn. 120000 -> "120.000đ"."""
    return f"{amount:,}".replace(",", ".") + "đ"


def total_points(bills):
    """Tổng điểm: mỗi hóa đơn được (số tiền // 10000) điểm. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng thì tổng điểm bằng 0
    if not bills:
        return 0
    # Bước đệ quy: điểm hóa đơn đầu + tổng điểm phần còn lại
    return (bills[0] // 10000) + total_points(bills[1:])


def count_big(bills, threshold):
    """Số hóa đơn có số tiền >= threshold. Đệ quy, không vòng lặp."""
    # Trường hợp cơ sở: danh sách rỗng thì có 0 hóa đơn đạt ngưỡng
    if not bills:
        return 0
    # Bước đệ quy: cộng 1 nếu hóa đơn đầu >= threshold, cộng tiếp phần còn lại
    current = 1 if bills[0] >= threshold else 0
    return current + count_big(bills[1:], threshold)


def largest(bills):
    """Hóa đơn lớn nhất; lịch sử rỗng trả None. Đệ quy, không vòng lặp, không dùng max()."""
    # Trường hợp cơ sở 1: danh sách rỗng trả về None
    if not bills:
        return None
    # Trường hợp cơ sở 2: chỉ còn 1 hóa đơn thì chính nó là lớn nhất
    if len(bills) == 1:
        return bills[0]
    # Bước đệ quy: tìm hóa đơn lớn nhất ở phần đuôi rồi so sánh với phần tử đầu
    max_rest = largest(bills[1:])
    return bills[0] if bills[0] > max_rest else max_rest


def add_bill(bills, amount_text):
    """Thêm hóa đơn vào cuối lịch sử, trả về số tiền. Lỗi (lịch sử giữ nguyên):
    "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"."""
    err_msg = "Số tiền phải là số nguyên từ 1.000 đến 5.000.000"
    clean_text = str(amount_text).strip()
    if not clean_text:
        raise ValueError(err_msg)

    # Kiểm tra chuỗi số nguyên hợp lệ (hỗ trợ dấu +/- ở đầu nếu có)
    if clean_text[0] in "+-":
        if not clean_text[1:].isdigit():
            raise ValueError(err_msg)
    elif not clean_text.isdigit():
        raise ValueError(err_msg)

    amount = int(clean_text)
    if amount < 1000 or amount > 5000000:
        raise ValueError(err_msg)

    bills.append(amount)
    return amount


def tier(points):
    """Có sẵn. Hạng thẻ theo điểm: dưới 50 "Thành viên", từ 50 "Bạc", từ 100 "Vàng", từ 200 "Kim cương"."""
    if points >= 200:
        return "Kim cương"
    if points >= 100:
        return "Vàng"
    if points >= 50:
        return "Bạc"
    return "Thành viên"