"""Kiểm tra tài khoản nhận tiền với danh sách cảnh báo lừa đảo của VietinBank."""
import timeit


def make_blacklist():
    """Có sẵn. Danh sách tài khoản cảnh báo mẫu (có số viết kèm dấu cách, dấu gạch)."""
    return ["1903 5566 7788", "0071000123456", "108-869-123-456", "19035566778899", "123456789", "9704 1234 5678"]


def money(amount):
    """Có sẵn. Số tiền có dấu chấm ngăn cách hàng nghìn."""
    return f"{amount:,}".replace(",", ".")


def normalize_account(text):
    """Bỏ dấu cách, dấu gạch; hợp lệ khi gồm 9 đến 14 chữ số."""
    account = text.replace(" ", "").replace("-", "")
    if not account.isdigit() or len(account) < 9 or len(account) > 14:
        raise ValueError("Số tài khoản phải gồm 9 đến 14 chữ số")
    return account


def build_index(accounts):
    """Set các số tài khoản đã chuẩn hóa (tạo một lần, tra nhiều lần)."""
    result = set()
    for account in accounts:
        result.add(normalize_account(account))
    return result


def check_transfer(index, account_text, amount_text):
    """Dòng kết quả kiểm tra một giao dịch."""
    account = normalize_account(account_text)
    amount_text = amount_text.strip()
    if not amount_text.isdigit() or int(amount_text) < 10000:
        raise ValueError("Số tiền phải là số nguyên từ 10000 trở lên")

    amount = int(amount_text)
    if account in index:
        return f"CHẶN: tài khoản {account} nằm trong danh sách cảnh báo"
    return f"Cho phép chuyển {money(amount)}đ tới {account}"


def add_to_blacklist(index, account_text):
    """Thêm tài khoản cảnh báo; trả số đã chuẩn hóa."""
    account = normalize_account(account_text)
    if account in index:
        raise ValueError("Tài khoản đã có trong danh sách cảnh báo")
    index.add(account)
    return account


def screen_batch(index, batch_text):
    """Kiểm tra một lô số tài khoản cách nhau dấu phẩy; trả (số bị chặn, tổng số, list số bị chặn theo thứ tự)."""
    accounts = batch_text.split(",")
    blocked_accounts = []
    for item in accounts:
        account = normalize_account(item.strip())
        if account in index:
            blocked_accounts.append(account)
    return len(blocked_accounts), len(accounts), blocked_accounts


def bench(sizes, queries=2000):
    """Mỗi n: (n, ms tra queries lần bằng `in` trên list, ms tra bằng `in` trên set). Dữ liệu dựng ngoài phần tính giờ."""
    rows = []
    for n in sizes:
        # Tạo dữ liệu trước khi bấm giờ để chỉ đo thao tác tra cứu.
        accounts_list = list(range(n))
        accounts_set = set(accounts_list)
        query = n - 1  # Phần tử cuối khiến list phải duyệt gần hết danh sách.

        list_seconds = timeit.timeit(
            lambda: query in accounts_list, number=queries
        )
        set_seconds = timeit.timeit(
            lambda: query in accounts_set, number=queries
        )
        rows.append((n, list_seconds * 1000, set_seconds * 1000))
    return rows
