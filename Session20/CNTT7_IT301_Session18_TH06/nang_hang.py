"""Danh sách chờ nâng hạng ghế của Vietnam Airlines: xếp ưu tiên theo nhiều tiêu chí bằng một khóa tuple."""

TIERS = ("Bạch kim", "Vàng", "Titan", "Bạc", "Thường")  # thứ tự ưu tiên giảm dần
TIER_RANK = {name: k for k, name in enumerate(TIERS)}    # Bạch kim -> 0, ..., Thường -> 4


def make_waitlist():
    """Có sẵn. Dữ liệu mẫu: list (mã, tên, hạng thẻ, điểm tích lũy, giờ check-in) theo thứ tự đăng ký chờ."""
    return [("VN1001", "An", "Bạc", 52000, "06:40"), ("VN1002", "Bình", "Vàng", 88000, "06:55"),
            ("VN1003", "Chi", "Bạch kim", 150000, "07:20"), ("VN1004", "Dũng", "Vàng", 88000, "06:30"),
            ("VN1005", "Giang", "Titan", 61000, "06:10"), ("VN1006", "Hà", "Thường", 0, "06:05"),
            ("VN1007", "Khánh", "Vàng", 120000, "07:05")]


def check_tier(text):
    """Chuẩn hóa hạng thẻ (không phân biệt hoa thường, bỏ khoảng trắng thừa); trả tên đúng trong TIERS."""
    if not isinstance(text, str):
        raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")
    cleaned = " ".join(text.strip().split()).lower()
    for tier in TIERS:
        if tier.lower() == cleaned:
            return tier
    raise ValueError("Hạng thẻ phải là một trong: Bạch kim, Vàng, Titan, Bạc, Thường")


def add_passenger(waitlist, code, name, tier_text, points_text, time_text):
    """Thêm hành khách vào cuối danh sách chờ; trả mã. Kiểm tra theo thứ tự: mã, trùng mã, tên, hạng, điểm, giờ."""
    # 1. Kiểm tra mã hành khách: VN + 4 chữ số
    norm_code = code.strip().upper() if isinstance(code, str) else ""
    if len(norm_code) != 6 or not norm_code.startswith("VN") or not norm_code[2:].isdigit():
        raise ValueError("Mã hành khách phải có dạng VN và 4 chữ số")

    # 2. Kiểm tra trùng mã trong waitlist
    if any(row[0] == norm_code for row in waitlist):
        raise ValueError(f"Hành khách đã trong danh sách chờ: {norm_code}")

    # 3. Kiểm tra tên không được để trống
    norm_name = " ".join(name.strip().split()) if isinstance(name, str) else ""
    if not norm_name:
        raise ValueError("Tên hành khách không được để trống")

    # 4. Kiểm tra và chuẩn hóa hạng thẻ
    norm_tier = check_tier(tier_text)

    # 5. Kiểm tra điểm tích lũy: số nguyên từ 0 đến 10.000.000
    if isinstance(points_text, bool):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    if isinstance(points_text, int):
        points = points_text
    elif isinstance(points_text, str):
        raw_pts = points_text.strip()
        if raw_pts.startswith(("+", "-")):
            sign, digits = raw_pts[0], raw_pts[1:]
            if not digits.isdigit():
                raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
            points = int(sign + digits)
        elif raw_pts.isdigit():
            points = int(raw_pts)
        else:
            raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")
    else:
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    if not (0 <= points <= 10_000_000):
        raise ValueError("Điểm tích lũy phải là số nguyên từ 0 đến 10000000")

    # 6. Kiểm tra giờ check-in: HH:MM hợp lệ (00:00 đến 23:59)
    norm_time = time_text.strip() if isinstance(time_text, str) else ""
    parts = norm_time.split(":")
    if (
        len(norm_time) != 5
        or len(parts) != 2
        or len(parts[0]) != 2
        or len(parts[1]) != 2
        or not (parts[0].isdigit() and parts[1].isdigit())
        or not (0 <= int(parts[0]) <= 23 and 0 <= int(parts[1]) <= 59)
    ):
        raise ValueError("Giờ check-in phải có dạng HH:MM")

    waitlist.append((norm_code, norm_name, norm_tier, points, norm_time))
    return norm_code


def priority_list(waitlist):
    """List MỚI theo thứ tự ưu tiên: hạng thẻ cao trước, điểm cao trước, check-in sớm trước, mã nhỏ trước.

    Một lần sorted với khóa tuple; hạng thẻ so bằng TIER_RANK, không so chuỗi tên hạng; không sửa waitlist.
    """
    return sorted(waitlist, key=lambda row: (TIER_RANK[row[2]], -row[3], row[4], row[0]))


def upgrade(waitlist, seats_text):
    """Cấp k ghế hạng Thương gia cho k người đầu danh sách ưu tiên: xóa họ khỏi waitlist, trả list người được cấp."""
    total = len(waitlist)
    if total == 0:
        raise ValueError("Danh sách chờ đang trống")

    if isinstance(seats_text, bool):
        raise ValueError(f"Số ghế phải từ 1 đến {total}")
    if isinstance(seats_text, int):
        seats = seats_text
    elif isinstance(seats_text, str):
        raw_seats = seats_text.strip()
        if raw_seats.startswith(("+", "-")):
            sign, digits = raw_seats[0], raw_seats[1:]
            if not digits.isdigit():
                raise ValueError(f"Số ghế phải từ 1 đến {total}")
            seats = int(sign + digits)
        elif raw_seats.isdigit():
            seats = int(raw_seats)
        else:
            raise ValueError(f"Số ghế phải từ 1 đến {total}")
    else:
        raise ValueError(f"Số ghế phải từ 1 đến {total}")

    if not (1 <= seats <= total):
        raise ValueError(f"Số ghế phải từ 1 đến {total}")

    upgraded = priority_list(waitlist)[:seats]
    upgraded_codes = {row[0] for row in upgraded}
    waitlist[:] = [row for row in waitlist if row[0] not in upgraded_codes]
    return upgraded