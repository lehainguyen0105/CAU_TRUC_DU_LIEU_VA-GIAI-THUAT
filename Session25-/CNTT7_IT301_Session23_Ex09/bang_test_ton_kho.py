"""Bảng test cho hàm lọc hàng sắp hết trên KiotViet, và công cụ đánh giá một bảng test."""

GROUPS = ["rỗng", "một phần tử", "có trùng", "đã xếp hoặc đảo ngược", "không tồn tại"]


def low_stock(stock, threshold):
    """Có sẵn. Bản đúng: list mã hàng có tồn nhỏ hơn threshold, theo mã tăng dần; stock là list (mã, tồn)."""
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v1(stock, threshold):
    """Có sẵn. Bản lỗi 1."""
    return sorted(code for code, quantity in stock if quantity <= threshold)


def low_stock_v2(stock, threshold):
    """Có sẵn. Bản lỗi 2."""
    return [code for code, quantity in stock if quantity < threshold]


def low_stock_v3(stock, threshold):
    """Có sẵn. Bản lỗi 3."""
    if min(quantity for code, quantity in stock) >= threshold:
        return []
    return sorted(code for code, quantity in stock if quantity < threshold)


def low_stock_v4(stock, threshold):
    """Có sẵn. Bản lỗi 4."""
    return sorted(code for code, quantity in stock if 0 < quantity < threshold)


BUGGY = [low_stock_v1, low_stock_v2, low_stock_v3, low_stock_v4]
WEAK = [(([("SP01", 2), ("SP02", 9)], 5), ["SP01"]), (([("SP01", 1), ("SP02", 3), ("SP03", 8)], 4), ["SP01", "SP02"])]

CASES = [
    (([], 5), []),  # rỗng; bắt bản lỗi 3 (ValueError trên min)
    (([("A", 9)], 5), []),  # một phần tử, không tồn tại
    (([("B", 1), ("A", 1)], 5), ["A", "B"]),  # có trùng, đã xếp hoặc đảo ngược; bắt bản lỗi 2 (không sort)
    (([("A", 5)], 5), []),  # một phần tử, không tồn tại; bắt bản lỗi 1 (dùng <=)
    (([("A", 0), ("B", 6)], 5), ["A"]),  # đã xếp hoặc đảo ngược; bắt bản lỗi 4 (bỏ tồn 0)
]


def groups_of(case):
    """Các nhóm biên mà một dòng ((stock, threshold), expected) thuộc về, theo thứ tự của GROUPS."""
    (stock, _threshold), expected = case
    matched = []

    if not stock:
        matched.append("rỗng")
    if len(stock) == 1:
        matched.append("một phần tử")

    quantities = [quantity for _code, quantity in stock]
    if len(set(quantities)) < len(quantities):
        matched.append("có trùng")

    codes = [code for code, _quantity in stock]
    if len(codes) >= 2 and (codes == sorted(codes) or codes == sorted(codes, reverse=True)):
        matched.append("đã xếp hoặc đảo ngược")

    if stock and not expected:
        matched.append("không tồn tại")

    return matched


def missing_groups(cases):
    """Các nhóm biên chưa có dòng nào trong bảng, theo thứ tự của GROUPS."""
    covered = set()
    for case in cases:
        covered.update(groups_of(case))
    return [group for group in GROUPS if group not in covered]


def first_kill(cases, func):
    """Số thứ tự (từ 1) của dòng đầu tiên làm func trả khác kết quả mong đợi hoặc báo lỗi; không có thì None."""
    for index, ((stock, threshold), expected) in enumerate(cases, start=1):
        stock_copy = list(stock)
        try:
            result = func(stock_copy, threshold)
        except Exception:
            return index
        if result != expected:
            return index
    return None


def table_report(cases, reference, buggy):
    """Các dòng đánh giá bảng test: bản đúng, nhóm còn thiếu, từng bản lỗi bị bắt ở dòng nào."""
    lines = []

    ref_fail = first_kill(cases, reference)
    if ref_fail is None:
        lines.append(f"{len(cases)} dòng, bản đúng: đạt cả")
    else:
        lines.append(f"{len(cases)} dòng, bản đúng: sai ở dòng {ref_fail}")

    missing = missing_groups(cases)
    if not missing:
        lines.append("nhóm còn thiếu: không")
    else:
        lines.append("nhóm còn thiếu: " + ", ".join(missing))

    for number, func in enumerate(buggy, start=1):
        killed_at = first_kill(cases, func)
        if killed_at is None:
            lines.append(f"bản lỗi {number}: LỌT")
        else:
            lines.append(f"bản lỗi {number}: bị bắt ở dòng {killed_at}")

    return lines


if __name__ == "__main__":
    print("Bảng của đồng nghiệp:")
    for line in table_report(WEAK, low_stock, BUGGY):
        print(" ", line)
    print("Bảng của bạn:")
    for line in table_report(CASES, low_stock, BUGGY):
        print(" ", line)