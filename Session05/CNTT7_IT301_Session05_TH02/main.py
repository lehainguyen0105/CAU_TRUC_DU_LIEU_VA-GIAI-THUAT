"""Chương trình menu dòng lệnh tiết kiệm tích lũy Techcombank. Chạy: python main.py"""
from tiet_kiem import money, parse_money, parse_rate, balance_after, months_to_reach, yearly_table


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== TECHCOMBANK - TIẾT KIỆM TÍCH LŨY =====")
    print("1. Nhập tiền gửi và lãi suất")
    print("2. Số dư sau n tháng")
    print("3. Số tháng để đạt mục tiêu")
    print("4. Bảng số dư cuối mỗi năm")
    print("5. Thoát")


def read_count(prompt, low, high, message):
    """Đọc một số nguyên từ low đến high; sai báo ValueError(message)."""
    raw = input(prompt).strip()
    try:
        value = int(raw)
    except ValueError:
        raise ValueError(message)
    if not (low <= value <= high):
        raise ValueError(message)
    return value


def main():
    """Vòng lặp menu. Chức năng 2-4 cần nhập thông tin ở chức năng 1 trước."""
    principal = None
    rate_bps = None

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            try:
                new_principal = parse_money(input("Tiền gửi (đồng): "))
                new_rate = parse_rate(input("Lãi suất (%/năm): "))
                principal = new_principal
                rate_bps = new_rate
                print(f"Đã lưu: gửi {money(principal)}, lãi {rate_bps / 100:.2f}%/năm.")
            except ValueError as err:
                print(f"Lỗi: {err}")

        elif choice in ("2", "3", "4"):
            if principal is None or rate_bps is None:
                print("Chưa nhập tiền gửi và lãi suất (chức năng 1).")
                continue

            if choice == "2":
                try:
                    months = read_count(
                        "Số tháng: ",
                        1,
                        600,
                        "Số tháng phải là số nguyên từ 1 đến 600.",
                    )
                    balance = balance_after(principal, rate_bps, months)
                    print(f"Sau {months} tháng: {money(balance)}")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            elif choice == "3":
                try:
                    target = parse_money(input("Số tiền mục tiêu (đồng): "))
                    months = months_to_reach(principal, rate_bps, target)
                    print(f"Cần {months} tháng để đạt {money(target)}.")
                except ValueError as err:
                    print(f"Lỗi: {err}")

            elif choice == "4":
                try:
                    years = read_count(
                        "Số năm: ",
                        1,
                        50,
                        "Số năm phải là số nguyên từ 1 đến 50.",
                    )
                    table = yearly_table(principal, rate_bps, years)
                    for idx, bal in enumerate(table, start=1):
                        print(f"Năm {idx}: {money(bal)}")
                except ValueError as err:
                    print(f"Lỗi: {err}")

        elif choice == "5":
            print("Cảm ơn quý khách đã sử dụng dịch vụ Techcombank!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()