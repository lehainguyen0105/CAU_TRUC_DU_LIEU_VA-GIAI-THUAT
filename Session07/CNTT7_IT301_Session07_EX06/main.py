"""Chương trình menu dòng lệnh theo dõi giá cổ phiếu SSI. Chạy: python main.py"""
from gia_co_phieu import make_prices, money, add_price, recent_average, best_trade, benchmark

SIZES = (50000, 100000, 200000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== SSI IBOARD - THEO DÕI GIÁ FPT =====")
    print("1. Thêm giá phiên mới")
    print("2. Xem k phiên gần nhất")
    print("3. Thời điểm mua bán tốt nhất trong quá khứ")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def parse_positive_int(text):
    """Kiểm tra chuỗi nhập vào là số nguyên dương (k >= 1)."""
    clean = text.strip()
    if not clean.isdigit() or int(clean) <= 0:
        raise ValueError("Số phiên phải là số nguyên dương")
    return int(clean)


def show_benchmark():
    """Chức năng 4: đo và in bảng hiệu năng thời gian và bộ nhớ."""
    rows = benchmark(SIZES)
    print("n | best_trade (ms) | getsizeof list giá (byte)")
    prev_ms = None
    for n, ms, size_bytes in rows:
        if prev_ms is None or prev_ms == 0:
            ms_text = f"{ms:.2f}"
        else:
            ratio = ms / prev_ms
            ms_text = f"{ms:.2f} (x{ratio:.1f})"
        print(f"{n} | {ms_text} | {size_bytes}")
        prev_ms = ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    prices = make_prices()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                text = input("Giá đóng cửa (đồng): ")
                session_count = add_price(prices, text)
                print(f"Đã thêm phiên {session_count}.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "2":
            try:
                k_text = input("Số phiên: ")
                k = parse_positive_int(k_text)
                recent, avg = recent_average(prices, k)
                if not recent:
                    print("Chưa có dữ liệu giá phiên nào.")
                else:
                    print(", ".join(money(p) for p in recent))
                    print(f"Trung bình {len(recent)} phiên: {money(avg)}")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice == "3":
            result = best_trade(prices)
            if result is None:
                print("Không có cách mua bán nào có lãi.")
            else:
                buy_session, sell_session, profit = result
                print(f"Mua phiên {buy_session}, bán phiên {sell_session}: lãi {money(profit)} mỗi cổ phiếu.")

        elif choice == "4":
            show_benchmark()

        elif choice == "5":
            print("Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()