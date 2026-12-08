"""Chương trình menu dòng lệnh lệnh chuyển tiền chờ Agribank. Chạy: python main.py"""
from lenh_cho import make_line, money, submit, pending_total, process, bench_drain, memory_per_item

SIZES = (10000, 20000, 40000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AGRIBANK - LỆNH CHUYỂN TIỀN CHỜ XỬ LÝ =====")
    print("1. Xem lệnh chờ")
    print("2. Nhập lệnh")
    print("3. Xử lý lệnh")
    print("4. Đo so sánh với list")
    print("5. Thoát")


def _xem_lenh_cho(line):
    """Hiển thị toàn bộ lệnh đang chờ và tổng số lượng + tổng tiền."""
    current = line.head
    while current is not None:
        ma_lenh, tai_khoan, so_tien = current.value
        print(f"{ma_lenh} | {tai_khoan} | {money(so_tien)}")
        current = current.next
    print(f"Tổng: {line.size} lệnh, {money(pending_total(line))}")


def _nhap_lenh(line):
    """Nhập lệnh chuyển tiền mới vào cuối hàng đợi."""
    tai_khoan = input("Tài khoản nhận: ")
    so_tien = input("Số tiền: ")
    try:
        ma_lenh, _, tien = submit(line, tai_khoan, so_tien)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return
    print(f"Đã nhập {ma_lenh}: {money(tien)}. Còn {line.size} lệnh chờ.")


def _xu_ly_lenh(line):
    """Xử lý tối đa k lệnh theo thứ tự FIFO."""
    k_text = input("Số lệnh cần xử lý: ")
    try:
        da_xu_ly = process(line, k_text)
    except ValueError as err:
        print(f"Lỗi: {err}")
        return
    for ma_lenh, _, tien in da_xu_ly:
        print(f"Đã xử lý {ma_lenh}: {money(tien)}")
    print(f"Còn {line.size} lệnh chờ.")


def _do_so_sanh():
    """Đo thời gian lấy hết từ đầu và bộ nhớ mỗi phần tử."""
    ket_qua = bench_drain(SIZES)
    slot_bytes, node_bytes = memory_per_item()
    print("n | pop(0) (ms) | remove_first (ms)")
    for n, t_list, t_line in ket_qua:
        print(f"{n} | {t_list:.1f} | {t_line:.1f}")
    print(f"Bộ nhớ mỗi phần tử: list {slot_bytes:.0f} byte, node {node_bytes} byte")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    line = make_line()
    while True:
        show_menu()
        try:
            chon = input("Chọn chức năng (1-5): ").strip()
        except EOFError:
            break

        if chon == "1":
            _xem_lenh_cho(line)
        elif chon == "2":
            _nhap_lenh(line)
        elif chon == "3":
            _xu_ly_lenh(line)
        elif chon == "4":
            _do_so_sanh()
        elif chon == "5":
            print("Agribank cảm ơn quý khách!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()