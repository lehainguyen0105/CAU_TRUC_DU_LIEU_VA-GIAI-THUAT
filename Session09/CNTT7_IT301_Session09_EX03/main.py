"""Chương trình CLI quản lý danh sách đặt cọc trước điện thoại mới của CellphoneS."""

from dat_coc import PAGE_SIZE, cancel_at, deposit, make_list, page, prioritize


def _in_menu_chinh() -> None:
    print("===== CELLPHONES - ĐẶT CỌC TRƯỚC =====")
    print("1. Xem danh sách")
    print("2. Khách đặt cọc")
    print("3. Chèn khách ưu tiên")
    print("4. Hủy suất theo vị trí")
    print("5. Thoát")


def _xu_ly_xem(customers) -> None:
    print("1. Toàn bộ  2. Một trang 3 khách")
    sub = input("Chọn cách xem: ").strip()
    if sub == "1":
        print(customers.to_text())
        print(f"Tổng: {customers.count()} khách")
    elif sub == "2":
        start_text = input("Từ vị trí: ").strip()
        try:
            items = page(customers, start_text)
        except ValueError as exc:
            print(f"Lỗi: {exc}")
            return
        for vt, ma in items:
            print(f"{vt}. {ma}")
    else:
        print("Lựa chọn không hợp lệ.")


def _xu_ly_dat_coc(customers) -> None:
    text = input("Mã khách: ").strip()
    try:
        ma, vt = deposit(customers, text)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return
    print(f"Đã nhận cọc của {ma}, vị trí {vt}.")


def _xu_ly_chen_uu_tien(customers) -> None:
    text = input("Mã khách: ").strip()
    largest = customers.count() + 1
    position_text = input(f"Vị trí chèn (1..{largest}): ").strip()
    try:
        ma, vt = prioritize(customers, text, position_text)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return
    print(f"Đã chèn {ma} vào vị trí {vt}.")


def _xu_ly_huy_suat(customers) -> None:
    if customers.count() == 0:
        print("Lỗi: Danh sách đặt cọc đang trống")
        return
    position_text = input(f"Vị trí hủy (1..{customers.count()}): ").strip()
    try:
        ma, vt = cancel_at(customers, position_text)
    except ValueError as exc:
        print(f"Lỗi: {exc}")
        return
    print(f"Đã hủy suất của {ma} (vị trí {vt}).")


def main() -> None:
    """Chạy vòng lặp menu chính."""
    customers = make_list()
    while True:
        _in_menu_chinh()
        try:
            chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if chon == "1":
            _xu_ly_xem(customers)
        elif chon == "2":
            _xu_ly_dat_coc(customers)
        elif chon == "3":
            _xu_ly_chen_uu_tien(customers)
        elif chon == "4":
            _xu_ly_huy_suat(customers)
        elif chon == "5":
            print("Đã lưu danh sách đặt cọc. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()