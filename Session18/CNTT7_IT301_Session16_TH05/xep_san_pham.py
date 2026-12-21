"""Xep san pham theo gia bang ba thuat toan don gian."""
import random
import timeit

ALGORITHMS = ["selection", "bubble", "insertion"]


def make_products():
    """Tao danh sach san pham mau."""
    return [
        ["DMX104", "Nồi cơm điện", 1290],
        ["DMX101", "Quạt đứng", 690],
        ["DMX107", "Máy xay sinh tố", 890],
        ["DMX102", "Bàn ủi hơi nước", 690],
        ["DMX110", "Lò vi sóng", 2190],
    ]


def add_product(products, code, name, price_text):
    """Kiem tra du lieu va them san pham vao cuoi danh sach."""
    code = code.strip().upper()
    name = name.strip()

    if len(code) != 6 or not code.startswith("DMX") or not code[3:].isdigit():
        raise ValueError("Mã phải có dạng DMX và 3 chữ số")
    for product in products:
        if product[0] == code:
            raise ValueError("Mã đã có: " + code)

    if not name:
        raise ValueError("Tên sản phẩm không được để trống")

    try:
        price = int(price_text)
    except (ValueError, TypeError):
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")
    if price < 10 or price > 100000:
        raise ValueError("Giá phải là số nguyên từ 10 đến 100000")

    products.append([code, name, price])
    return code


def sort_products(products, algorithm):
    """Tra ve danh sach moi da xep va so lan so sanh gia."""
    if algorithm not in ALGORITHMS:
        raise ValueError("Thuật toán phải là selection, bubble hoặc insertion")

    result = [product[:] for product in products]
    comparisons = 0
    size = len(result)

    if algorithm == "selection":
        for i in range(size):
            smallest = i
            for j in range(i + 1, size):
                comparisons += 1
                if result[j][2] < result[smallest][2]:
                    smallest = j
            result[i], result[smallest] = result[smallest], result[i]

    elif algorithm == "bubble":
        for i in range(size - 1):
            changed = False
            for j in range(size - 1 - i):
                comparisons += 1
                if result[j][2] > result[j + 1][2]:
                    result[j], result[j + 1] = result[j + 1], result[j]
                    changed = True
            if not changed:
                break

    else:
        for i in range(1, size):
            current = result[i]
            j = i - 1
            while j >= 0:
                comparisons += 1
                if result[j][2] > current[2]:
                    result[j + 1] = result[j]
                    j -= 1
                else:
                    break
            result[j + 1] = current

    return result, comparisons


def bench(sizes):
    """Do thoi gian (ms) cua ba cach sap xep tren du lieu ngau nhien."""
    random.seed(5)
    rows = []
    for size in sizes:
        products = []
        for i in range(size):
            products.append(["DMX%03d" % (i % 1000), "San pham", random.randint(10, 100000)])

        times = []
        for algorithm in ALGORITHMS:
            seconds = timeit.timeit(
                lambda: sort_products(products, algorithm), number=1
            )
            times.append(max(seconds * 1000, 0.000001))
        rows.append((size, times[0], times[1], times[2]))
    return rows
