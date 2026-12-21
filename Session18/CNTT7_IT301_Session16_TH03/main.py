"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def _format_show(show):
    """Định dạng một dòng suất chiếu; 0 ghế in Hết vé."""
    seats_text = "Hết vé" if show[3] == 0 else f"{show[3]} ghế trống"
    return f"{show[0]} | {show[2]} | {show[1]} | {seats_text}"


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ (1. Theo giờ chiếu, 2. Theo ghế trống); lỗi in "Lỗi: <thông báo>"."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            sub = input("Xếp theo (1-2): ").strip()
            if sub == "1":
                mode = "gio"
            elif sub == "2":
                mode = "ghe"
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue

            ordered, passes = sort_shows(shows, mode)
            for row in ordered:
                print(_format_show(row))
            print(f"(xếp xong sau {passes} lượt)")

        elif choice == "2":
            code = input("Mã suất: ")
            title = input("Tên phim: ")
            time_str = input("Giờ chiếu (HH:MM): ")
            seats = input("Số ghế trống: ")
            try:
                added_code = add_show(shows, code, title, time_str, seats)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                print(f"Đã thêm suất {added_code}")

        elif choice == "3":
            code = input("Mã suất: ")
            tickets = input("Số vé: ")
            try:
                remaining = book(shows, code, tickets)
            except ValueError as err:
                print(f"Lỗi: {err}")
            else:
                print(f"Đặt vé thành công. Còn {remaining} ghế")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()