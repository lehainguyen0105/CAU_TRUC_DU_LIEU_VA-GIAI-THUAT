"""Chương trình menu dòng lệnh màn hình bếp Jollibee. Chạy: python main.py"""
from man_hinh_bep import make_board, add_order, finish, bench_window

SIZES = (1000, 2000, 4000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== JOLLIBEE - MÀN HÌNH BẾP =====")
    print("1. Xem màn hình")
    print("2. Thêm đơn")
    print("3. Bếp làm xong đơn")
    print("4. Đo ba cách giữ N đơn gần nhất")
    print("5. Thoát")


def _print_board(board):
    """In các đơn hiện có trên màn hình và tổng số đơn."""
    if not board.orders:
        print("(trống)")
    else:
        for code, dish in board.orders:
            print(f"{code} | {dish}")
    print(f"Đang hiện {len(board.orders)}/6 đơn")


def _print_benchmark(rows):
    """In bảng kết quả đo thời gian của ba cách giữ N đơn gần nhất."""
    print("n | del items[0] (ms) | cắt lát (ms) | deque (ms)")
    for n, ms_del, ms_slice, ms_deque in rows:
        print(f"{n} | {ms_del:.1f} | {ms_slice:.1f} | {ms_deque:.1f}")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    board = make_board()
    show_menu()

    while True:
        choice = input("Chọn chức năng (1-5): ").strip()

        if choice == "1":
            _print_board(board)
        elif choice == "2":
            dish = input("Món: ")
            try:
                (code, clean_dish), evicted = add_order(board, dish)
                print(f"Đã thêm {code}: {clean_dish}.")
                if evicted is not None:
                    print(f"{evicted[0]} rời màn hình.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "3":
            code = input("Mã đơn làm xong: ")
            try:
                done_code, done_dish = finish(board, code)
                print(f"Đã xong {done_code}: {done_dish}.")
            except ValueError as err:
                print(f"Lỗi: {err}")
        elif choice == "4":
            rows = bench_window(SIZES)
            _print_benchmark(rows)
        elif choice == "5":
            print("Bếp đóng ca. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")

        if choice != "5":
            show_menu()


if __name__ == "__main__":
    main()