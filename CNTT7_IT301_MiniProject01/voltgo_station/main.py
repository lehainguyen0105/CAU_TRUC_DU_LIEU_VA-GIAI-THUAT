"""Phần 2 (AI-1): chương trình menu VoltGo. Chạy: python main.py"""
from tram_sac import TramSac, chuan_hoa_bien_so
from lich_sac import LichSac
from tien_sac import tien_sac, dinh_dang_tien
from do_hieu_nang import do_goi_het

MENU = """===== VOLTGO - QUẢN LÝ TRẠM SẠC =====
1. Xe đến trạm
2. Gọi xe vào trụ sạc
3. Xe rời hàng chờ
4. Xem hàng chờ
5. Đặt lịch sạc
6. Huỷ lịch sạc
7. Hoàn tác lịch
8. Làm lại lịch
9. Tính tiền sạc
10. Đo hiệu năng hàng đợi
0. Thoát"""


def noi(ds):
    """Nối list biển số thành chuỗi, rỗng thì "trống"."""
    return ", ".join(ds) if ds else "trống"


def _doc_kwh(text):
    """Kiểm tra và trả về số nguyên kWh trong khoảng 1..200."""
    s = text.strip()
    if not s or not s.isdigit():
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    val = int(s)
    if val < 1 or val > 200:
        raise ValueError("Số kWh phải là số nguyên từ 1 đến 200")
    return val


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    # HOAN_THIEN
    tram = TramSac()
    lich = LichSac()
    print(MENU)

    while True:
        chon = input("Chọn chức năng (0-10): ").strip()
        try:
            match chon:
                case "1":
                    bs_text = input("Biển số: ")
                    pin_text = input("Phần trăm pin: ")
                    loai, bs = tram.xe_den(bs_text, pin_text)
                    ten_hang = "hàng ưu tiên" if loai == "uu_tien" else "hàng thường"
                    print(f"Đã xếp {bs} vào {ten_hang}.")
                case "2":
                    xe = tram.goi_xe()
                    if xe is None:
                        print("Không có xe đang chờ.")
                    else:
                        print(f"Mời xe {xe} vào trụ sạc.")
                case "3":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if tram.roi_hang(bs):
                        print(f"Xe {bs} đã rời hàng chờ.")
                    else:
                        print("Lỗi: Không tìm thấy xe trong hàng chờ")
                case "4":
                    ds_ut = tram.hang_uu_tien.to_list()
                    ds_th = tram.hang_thuong.to_list()
                    ds_gd = list(tram.gan_day)
                    print(f"Ưu tiên ({len(ds_ut)}): {noi(ds_ut)}")
                    print(f"Thường ({len(ds_th)}): {noi(ds_th)}")
                    print(f"Vừa gọi: {noi(ds_gd)}")
                case "5":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    lich.dat_lich(bs)
                    print(f"Đã đặt lịch cho {bs}.")
                    print(f"Lịch sạc: {noi(lich.ds_lich)}")
                case "6":
                    bs = chuan_hoa_bien_so(input("Biển số: "))
                    if lich.huy_lich(bs):
                        print(f"Đã huỷ lịch của {bs}.")
                        print(f"Lịch sạc: {noi(lich.ds_lich)}")
                    else:
                        print("Lỗi: Không có lịch của xe này")
                case "7":
                    bs = lich.hoan_tac()
                    if bs is None:
                        print("Không có thao tác để hoàn tác.")
                    else:
                        print(f"Đã hoàn tác thao tác của {bs}.")
                        print(f"Lịch sạc: {noi(lich.ds_lich)}")
                case "8":
                    bs = lich.lam_lai()
                    if bs is None:
                        print("Không có thao tác để làm lại.")
                    else:
                        print(f"Đã làm lại thao tác của {bs}.")
                        print(f"Lịch sạc: {noi(lich.ds_lich)}")
                case "9":
                    kwh = _doc_kwh(input("Số kWh: "))
                    so_tien = tien_sac(kwh)
                    print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(so_tien)}")
                case "10":
                    print("n | list.pop(0) (ms) | LinkedQueue (ms) | deque (ms)")
                    for n, ms_list, ms_linked, ms_deque in do_goi_het([20000, 40000, 80000]):
                        print(f"{n} | {ms_list} | {ms_linked} | {ms_deque}")
                case "0":
                    print("Tạm biệt!")
                    print()
                    break
                case _:
                    print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        except ValueError as err:
            print(f"Lỗi: {err}")
        print()


if __name__ == "__main__":
    main()