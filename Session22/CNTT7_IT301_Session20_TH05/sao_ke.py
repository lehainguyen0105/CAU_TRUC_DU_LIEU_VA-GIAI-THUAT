"""Sao kê tài khoản BIDV theo ngày: sổ giao dịch luôn xếp theo ngày; tra khoảng ngày bằng bisect; đo so với cách duyệt cả sổ."""
from bisect import bisect_left, bisect_right
import random
import timeit

MAX_AMOUNT = 500_000_000
MAX_NOTE_LEN = 30


def make_rows():
    """Có sẵn. Dữ liệu mẫu: list (ngày, mã, số tiền, nội dung) xếp theo ngày; cùng ngày theo thứ tự phát sinh."""
    return [("2026-12-01", "GD0001", 15000000, "Nhận lương"), ("2026-12-01", "GD0002", -350000, "Thanh toán điện"),
            ("2026-12-03", "GD0003", -1200000, "Chuyển khoản"), ("2026-12-05", "GD0004", -89000, "Mua sắm online"),
            ("2026-12-05", "GD0005", 2000000, "Nhận chuyển khoản"), ("2026-12-05", "GD0006", -45000, "Cà phê"),
            ("2026-12-08", "GD0007", -5000000, "Gửi tiết kiệm"), ("2026-12-10", "GD0008", -150000, "Nạp điện thoại")]


def money(value):
    """Có sẵn. -350000 -> "-350.000đ"."""
    return "{:,}".format(value).replace(",", ".") + "đ"


def check_date(text):
    """Có sẵn. Ngày dạng YYYY-MM-DD (tháng 01-12, ngày 01-31); trả chuỗi đã bỏ khoảng trắng."""
    t = text.strip()
    p = t.split("-")
    if len(t) != 10 or len(p) != 3 or not all(x.isdigit() for x in p) or len(p[0]) != 4 \
            or not 1 <= int(p[1]) <= 12 or not 1 <= int(p[2]) <= 31:
        raise ValueError("Ngày phải có dạng YYYY-MM-DD")
    return t


def period_scan(rows, start, end):
    """Có sẵn. Bản cũ: duyệt cả sổ, trả các giao dịch có start <= ngày <= end."""
    return [r for r in rows if start <= r[0] <= end]


def _parse_amount(amount_text):
    """Kiểm tra số tiền nguyên khác 0 trong [-500000000, 500000000]."""
    if isinstance(amount_text, bool):
        raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")
    if isinstance(amount_text, int):
        amount = amount_text
    elif isinstance(amount_text, str):
        raw = amount_text.strip()
        if not raw:
            raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")
        # Chỉ chấp nhận một dấu +/- ở đầu (từ chối "--5", "1.5", "abc").
        if raw.startswith(("+", "-")):
            sign, body = raw[0], raw[1:]
            if not body.isdigit():
                raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")
            amount = int(sign + body)
        elif raw.isdigit():
            amount = int(raw)
        else:
            raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")
    else:
        raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")

    if amount == 0 or not (-MAX_AMOUNT <= amount <= MAX_AMOUNT):
        raise ValueError("Số tiền phải là số nguyên khác 0, từ -500000000 đến 500000000")
    return amount


class Statement:
    """Sổ giao dịch luôn xếp theo ngày; dates là list ngày song song với rows (dates[i] == rows[i][0])."""

    def __init__(self, rows=()):
        self.rows = list(rows)
        self.dates = [r[0] for r in self.rows]
        self.next_no = len(self.rows) + 1

    def add(self, date_text, amount_text, note):
        """Thêm giao dịch; cùng ngày thì đứng sau các giao dịch đã có của ngày đó. Trả (mã mới, vị trí đã chèn)."""
        # Kiểm tra trước khi đổi trạng thái để lỗi không thêm và không tăng next_no.
        date_val = check_date(date_text)
        amount_val = _parse_amount(amount_text)
        note_val = note.strip() if isinstance(note, str) else ""
        if not (1 <= len(note_val) <= MAX_NOTE_LEN):
            raise ValueError("Nội dung phải có từ 1 đến 30 ký tự")

        # bisect_right đặt giao dịch mới sau mọi giao dịch cùng ngày đã có.
        pos = bisect_right(self.dates, date_val)
        code = f"GD{self.next_no:04d}"
        self.rows.insert(pos, (date_val, code, amount_val, note_val))
        self.dates.insert(pos, date_val)
        self.next_no += 1
        return code, pos

    def bounds(self, start_text, end_text):
        """Trả (vị trí đầu, vị trí sau cuối) của khoảng ngày [start, end] (gồm cả hai đầu). Dùng bisect, không vòng lặp."""
        start_val = check_date(start_text)
        end_val = check_date(end_text)
        if start_val > end_val:
            raise ValueError(f"Khoảng ngày không hợp lệ: {start_val} - {end_val}")

        # bisect_left tìm đầu khoảng (>= start); bisect_right tìm ngay sau cuối khoảng (<= end).
        left = bisect_left(self.dates, start_val)
        right = bisect_right(self.dates, end_val)
        return left, right

    def period(self, start_text, end_text):
        """Các giao dịch trong khoảng ngày (list MỚI)."""
        left, right = self.bounds(start_text, end_text)
        return self.rows[left:right]

    def summary(self, start_text, end_text):
        """Trả (số giao dịch, tổng tiền vào, tổng tiền ra) trong khoảng ngày; tiền ra là số âm."""
        items = self.period(start_text, end_text)
        total_in = 0
        total_out = 0
        for _, _, amount, _ in items:
            if amount > 0:
                total_in += amount
            else:
                total_out += amount
        return len(items), total_in, total_out


def fake_rows(rng, count):
    """Có sẵn. Sổ giả: count giao dịch trong năm 2026, xếp theo ngày."""
    days = sorted("2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28)) for _ in range(count))
    return [(d, "GD%06d" % k, rng.choice((-1, 1)) * rng.randint(1, 500) * 1000, "x") for k, d in enumerate(days)]


def benchmark(sizes=(20000, 40000, 80000), queries=200):
    """Mỗi n một dòng (n, ms duyệt cả sổ, ms bisect) cho cùng queries khoảng ngày ngẫu nhiên; hạt giống 20."""
    results = []
    for n in sizes:
        rng = random.Random(20)
        rows = fake_rows(rng, n)
        stmt = Statement(rows)
        pairs = []
        for _ in range(queries):
            a = "2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28))
            b = "2026-%02d-%02d" % (rng.randint(1, 12), rng.randint(1, 28))
            pairs.append((min(a, b), max(a, b)))

        scan_sec = timeit.timeit(
            lambda: [period_scan(rows, x, y) for x, y in pairs],
            number=1,
        )
        bisect_sec = timeit.timeit(
            lambda: [stmt.bounds(x, y) for x, y in pairs],
            number=1,
        )
        results.append((n, scan_sec * 1000, bisect_sec * 1000))
    return results