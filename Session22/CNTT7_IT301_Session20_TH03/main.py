"""Chương trình menu dòng lệnh lọc sản phẩm theo giá Nguyễn Kim. Chạy: python main.py"""
from loc_gia import make_catalog, money, check_price, in_range, below, at_least, suggest, add_product


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== NGUYỄN KIM - LỌC SẢN PHẨM THEO GIÁ =====")
    print("1. Xem danh mục")
    print("2. Lọc theo giá")
    print("3. Gợi ý theo ngân sách")
    print("4. Thêm sản phẩm")
    print("5. Thoát")


def show_rows(rows):
    """Có sẵn. In từng dòng "1. NK1007 | Nồi chiên không dầu | 2.490.000đ" và dòng tổng."""
    for k, (price, code, name) in enumerate(rows, 1):
        print("%d. %s | %s | %s" % (k, code, name, money(price)))
    print("Có %d sản phẩm" % len(rows))


def filter_menu(catalog):
    """Menu phụ lọc giá: 1 trong khoảng, 2 dưới mức giá, 3 từ mức giá trở lên, 4 quay lại."""
    while True:
        print("1. Trong khoảng giá")
        print("2. Dưới mức giá")
        print("3. Từ mức giá trở lên")
        print("4. Quay lại")
        choice = input("Chọn cách lọc (1-4): ").strip()

        if choice == "1":
            raw_low = input("Giá từ: ")
            raw_high = input("Giá đến: ")
            try:
                low = check_price(raw_low)
                high = check_price(raw_high)
                rows = in_range(catalog, low, high)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                show_rows(rows)
        elif choice == "2":
            raw_max = input("Giá tối đa: ")
            try:
                max_price = check_price(raw_max)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                show_rows(below(catalog, max_price))
        elif choice == "3":
            raw_min = input("Giá tối thiểu: ")
            try:
                min_price = check_price(raw_min)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                show_rows(at_least(catalog, min_price))
        elif choice == "4":
            return
        else:
            print("Lỗi: Lựa chọn lọc phải từ 1 đến 4")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    catalog = make_catalog()
    codes = {row[1] for row in catalog}

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            show_rows(catalog)
        elif choice == "2":
            filter_menu(catalog)
        elif choice == "3":
            raw_budget = input("Ngân sách: ")
            try:
                budget = check_price(raw_budget)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                best, nxt = suggest(catalog, budget)
                if best is None:
                    print("Vừa túi tiền nhất: không có")
                else:
                    print(f"Vừa túi tiền nhất: {best[1]} | {best[2]} | {money(best[0])}")
                if nxt is None:
                    print("Rẻ nhất vượt ngân sách: không có")
                else:
                    print(f"Rẻ nhất vượt ngân sách: {nxt[1]} | {nxt[2]} | {money(nxt[0])}")
        elif choice == "4":
            raw_price = input("Giá: ")
            code_text = input("Mã sản phẩm: ")
            name_text = input("Tên sản phẩm: ")
            try:
                item, idx = add_product(catalog, codes, raw_price, code_text, name_text)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                print(f"Đã thêm {item[1]} ở vị trí {idx + 1}")
        elif choice == "5":
            print(f"Danh mục có {len(catalog)} sản phẩm. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()