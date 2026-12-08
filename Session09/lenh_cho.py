"""Nghiệp vụ lệnh chuyển tiền chờ xử lý tại Agribank.

Lệnh là tuple (mã lệnh, số tài khoản nhận, số tiền). Lệnh được xử lý theo thứ tự nhập: lấy ở head, nhập ở tail.
Danh sách lệnh là danh sách liên kết đơn có head, tail, size. Không dùng list Python để lưu danh sách lệnh.
"""
import re
import sys
import timeit

_ACCOUNT_RE = re.compile(r"^\d{13}$")
MIN_AMOUNT = 10_000
MAX_AMOUNT = 500_000_000


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class OrderLine:
    """Danh sách liên kết đơn có head, tail, size; issued là số lệnh đã cấp mã."""

    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self.issued = 0

    def add_last(self, value):
        """Thêm value sau tail, tăng size."""
        new_node = Node(value, None)
        if self.tail is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node
        self.size += 1

    def remove_first(self):
        """Lấy và trả về giá trị ở head, giảm size; rỗng báo IndexError("danh sách rỗng, không có phần tử để lấy")."""
        if self.head is None or self.size == 0:
            raise IndexError("danh sách rỗng, không có phần tử để lấy")
        removed = self.head
        self.head = self.head.next
        self.size -= 1
        if self.head is None:
            self.tail = None
        removed.next = None
        return removed.value


def money(value):
    """Có sẵn. 2500000 -> "2.500.000đ"."""
    return f"{value:,}".replace(",", ".") + "đ"


def _parse_account(account_text):
    """Kiểm tra và chuẩn hóa số tài khoản gồm đúng 13 chữ số."""
    acc = account_text.strip()
    if not _ACCOUNT_RE.match(acc):
        raise ValueError("Số tài khoản phải gồm 13 chữ số")
    return acc


def _parse_amount(amount_text):
    """Kiểm tra số tiền là số nguyên từ 10.000 đến 500.000.000."""
    raw = amount_text.strip()
    if raw == "" or any(ch for ch in raw.lstrip("+") if not ch.isdigit()):
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    try:
        amount = int(raw)
    except ValueError:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000") from None
    if amount < MIN_AMOUNT or amount > MAX_AMOUNT:
        raise ValueError("Số tiền phải là số nguyên từ 10.000 đến 500.000.000")
    return amount


def _parse_positive_k(k_text):
    """Kiểm tra số lệnh k là số nguyên dương."""
    raw = k_text.strip()
    if raw == "" or any(ch for ch in raw if not ch.isdigit()):
        raise ValueError("Số lệnh phải là số nguyên dương")
    k = int(raw)
    if k < 1:
        raise ValueError("Số lệnh phải là số nguyên dương")
    return k


def submit(line, account_text, amount_text):
    """Nhập lệnh: tài khoản đủ 13 chữ số, số tiền là số nguyên 10.000 đến 500.000.000. Mã lệnh "LC" + số lệnh đã cấp (4 chữ số).
    Lỗi: "Số tài khoản phải gồm 13 chữ số", "Số tiền phải là số nguyên từ 10.000 đến 500.000.000". Trả về lệnh vừa nhập."""
    acc = _parse_account(account_text)
    amt = _parse_amount(amount_text)
    line.issued += 1
    code = f"LC{line.issued:04d}"
    order = (code, acc, amt)
    line.add_last(order)
    return order


def make_line():
    """Có sẵn. Danh sách mẫu 4 lệnh."""
    line = OrderLine()
    for account, amount in [("1500201234567", "2500000"), ("3100205551234", "15000000"),
                            ("1500209876543", "750000"), ("5400201112223", "120000000")]:
        submit(line, account, amount)
    return line


def pending_total(line):
    """Tổng số tiền các lệnh đang chờ, duyệt từ head."""
    total = 0
    curr = line.head
    while curr is not None:
        total += curr.value[2]
        curr = curr.next
    return total


def process(line, k_text):
    """Xử lý tối đa k lệnh (k nguyên dương) theo thứ tự, trả về list lệnh đã xử lý.
    Lỗi: "Số lệnh phải là số nguyên dương"; không còn lệnh: "Không có lệnh chờ xử lý"."""
    k = _parse_positive_k(k_text)
    if line.size == 0 or line.head is None:
        raise ValueError("Không có lệnh chờ xử lý")
    limit = k if k < line.size else line.size
    processed = []
    for _ in range(limit):
        processed.append(line.remove_first())
    return processed


def _drain_list(items):
    """Xả hết phần tử từ đầu list."""
    while items:
        items.pop(0)


def _drain_line(line):
    """Xả hết phần tử từ đầu OrderLine."""
    while line.size > 0:
        line.remove_first()


def bench_drain(sizes, number=1):
    """Với từng n: dựng sẵn list và OrderLine n phần tử (không tính giờ), đo (ms) lấy hết từ đầu bằng pop(0) và bằng remove_first.
    Trả về list bộ (n, ms list, ms danh sách liên kết)."""
    runs = max(1, int(number))
    results = []
    for n in sizes:
        list_ms_total = 0.0
        line_ms_total = 0.0
        for _ in range(runs):
            py_list = list(range(n))
            line = OrderLine()
            for idx in range(n):
                line.add_last(idx)

            t_list = timeit.Timer(lambda seq=py_list: _drain_list(seq)).timeit(number=1) * 1000.0
            t_line = timeit.Timer(lambda q=line: _drain_line(q)).timeit(number=1) * 1000.0
            list_ms_total += t_list
            line_ms_total += t_line

        results.append((n, list_ms_total / runs, line_ms_total / runs))
    return results


def memory_per_item():
    """Byte cho mỗi phần tử: list = (getsizeof([0] * 1000) - getsizeof([])) / 1000; node = getsizeof(Node(0)) + getsizeof(Node(0).__dict__).
    Không tính bộ nhớ của chính giá trị. Trả về (byte mỗi ô list, byte mỗi node)."""
    list_bytes = (sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000
    sample = Node(0)
    node_bytes = sys.getsizeof(sample) + sys.getsizeof(sample.__dict__)
    return list_bytes, node_bytes