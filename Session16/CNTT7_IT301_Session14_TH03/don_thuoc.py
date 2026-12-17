"""Gom đơn thuốc theo khách cho Nhà thuốc An Khang: tạo đơn, tra đơn của khách, thuốc mua nhiều nhất, hủy đơn."""


def make_book():
    """Có sẵn. Sổ đơn mẫu: 3 đơn của 2 khách."""
    book = {"orders": {}, "by_phone": {}, "next": 1}
    for phone, items in (("0912345678", "PARA x2, VITC x1"), ("0987654321", "AMOX x1"), ("0912345678", "VITC x3")):
        add_order(book, phone, items)
    return book


def _clean_phone(phone_text):
    return "".join(phone_text.split())


def _validate_phone(phone_text):
    cleaned = _clean_phone(phone_text)
    if len(cleaned) != 10 or not cleaned.startswith("0") or not cleaned.isascii() or not cleaned.isdigit():
        raise ValueError("Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0")
    return cleaned


def _is_valid_code(code):
    if len(code) < 2 or len(code) > 8 or not code.isascii():
        return False
    for ch in code:
        if not (ch.isupper() or ch.isdigit()):
            return False
    return True


def parse_items(text):
    """List (mã thuốc, số lượng) từ chuỗi kiểu "PARA x2, VITC x1"."""
    parts = text.split(",")
    items = []
    seen = set()

    for raw_part in parts:
        part = raw_part.strip()
        tokens = part.split()
        if len(tokens) != 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        code = tokens[0].upper()
        qty_token = tokens[1]

        if not _is_valid_code(code):
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        if not qty_token.startswith("x") or len(qty_token) < 2:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        qty_str = qty_token[1:]
        if not qty_str.isascii() or not qty_str.isdigit():
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        qty = int(qty_str)
        if qty < 1 or qty > 10:
            raise ValueError(f"Dòng thuốc sai dạng: {part}")

        # Dùng set để kiểm tra thuốc lặp O(1) trung bình trong đơn
        if code in seen:
            raise ValueError(f"Thuốc lặp trong đơn: {code}")

        seen.add(code)
        items.append((code, qty))

    return items


def add_order(book, phone_text, items_text):
    """Tạo đơn mới; trả mã đơn DTxxxx."""
    phone = _validate_phone(phone_text)
    items = parse_items(items_text)

    # Chỉ tăng mã đơn sau khi kiểm tra hợp lệ toàn bộ dữ liệu
    order_id = f"DT{book['next']:04d}"
    book["next"] += 1

    book["orders"][order_id] = {
        "id": order_id,
        "phone": phone,
        "items": items,
    }
    # Gom mã đơn theo khách qua dict của list + setdefault
    book["by_phone"].setdefault(phone, []).append(order_id)
    return order_id


def orders_of(book, phone_text):
    """List mã đơn của khách theo thứ tự tạo."""
    phone = _clean_phone(phone_text)
    # Tra trực tiếp by_phone trong O(1) trung bình, không duyệt toàn bộ đơn
    order_ids = book["by_phone"].get(phone)
    if not order_ids:
        raise ValueError(f"Khách {phone} chưa có đơn")
    return list(order_ids)


def top_medicine(book, phone_text):
    """(mã thuốc, tổng số lượng) khách mua nhiều nhất; bằng nhau thì thuốc xuất hiện trước."""
    order_ids = orders_of(book, phone_text)
    totals = {}

    for order_id in order_ids:
        order = book["orders"].get(order_id)
        if order is None:
            continue
        for code, qty in order["items"]:
            totals[code] = totals.get(code, 0) + qty

    best_code = None
    best_qty = -1
    for code, total_qty in totals.items():
        if total_qty > best_qty:
            best_qty = total_qty
            best_code = code

    return (best_code, best_qty)


def cancel_order(book, order_text):
    """Hủy đơn; trả số điện thoại của đơn."""
    order_id = order_text.strip().upper()
    order = book["orders"].pop(order_id, None)
    if order is None:
        raise ValueError(f"Không có đơn {order_id}")

    phone = order["phone"]
    phone_orders = book["by_phone"].get(phone)
    if phone_orders and order_id in phone_orders:
        phone_orders.remove(order_id)
        if not phone_orders:
            del book["by_phone"][phone]

    return phone