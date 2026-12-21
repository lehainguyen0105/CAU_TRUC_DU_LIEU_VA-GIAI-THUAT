"""Chuong trinh menu xep san pham Dien May Xanh. Chay: python main.py"""
from xep_san_pham import make_products, add_product, sort_products, bench, ALGORITHMS


def show_menu():
    """In menu chinh."""
    print()
    print("===== ĐIỆN MÁY XANH - XẾP SẢN PHẨM THEO GIÁ =====")
    print("1. Xem sản phẩm theo giá")
    print("2. Thêm sản phẩm")
    print("3. Đo thời gian ba thuật toán")
    print("4. Thoát")


def main():
    """Lap menu va xu ly lua chon cua nguoi dung."""
    products = make_products()

    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            print("1. Selection sort")
            print("2. Bubble sort")
            print("3. Insertion sort")
            algorithm_choice = input("Chọn thuật toán: ").strip()
            if algorithm_choice not in ("1", "2", "3"):
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3.")
                continue

            algorithm = ALGORITHMS[int(algorithm_choice) - 1]
            rows, comparisons = sort_products(products, algorithm)
            for product in rows:
                print(f"{product[0]} | {product[1]} | {product[2]} nghìn")
            print("Số phép so sánh:", comparisons)

        elif choice == "2":
            code = input("Mã sản phẩm: ")
            name = input("Tên sản phẩm: ")
            price = input("Giá (nghìn đồng): ")
            try:
                added_code = add_product(products, code, name, price)
                print("Đã thêm", added_code)
            except ValueError as error:
                print("Lỗi:", error)

        elif choice == "3":
            rows = bench([2000])
            print("n | selection (ms) | bubble (ms) | insertion (ms)")
            for row in rows:
                print(f"{row[0]} | {row[1]:.3f} | {row[2]:.3f} | {row[3]:.3f}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
