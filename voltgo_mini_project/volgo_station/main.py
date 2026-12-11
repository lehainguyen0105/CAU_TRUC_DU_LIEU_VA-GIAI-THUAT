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


def main():
    """Vòng lặp menu: in MENU một lần, sau đó mỗi lượt hỏi "Chọn chức năng (0-10): ",
    làm chức năng tương ứng, in một dòng trống. Thông báo đúng từng chữ như mục 3.2 của tài liệu SRS.
    Không dừng vì lỗi ở bất kỳ thao tác nào."""
    tram = TramSac()
    lich = LichSac()
    print(MENU)
    while True:
        lua_chon = input("Chọn chức năng (0-10): ").strip()
        try:
            so = int(lua_chon)
        except ValueError:
            so = -1

        if so == 0:
            print("Tạm biệt!")
            break
        elif so == 1:
            try:
                bien_so = input("Nhập biển số: ")
                pin = input("Nhập pin (0-100): ")
                loai, bien_so = tram.xe_den(bien_so, pin)
                if loai == "uu_tien":
                    print(f"Đã xếp {bien_so} vào hàng ưu tiên.")
                else:
                    print(f"Đã xếp {bien_so} vào hàng thường.")
            except ValueError as loi:
                print(loi)
        elif so == 2:
            bien_so = tram.goi_xe()
            if bien_so is None:
                print("Hàng chờ trống.")
            else:
                print(f"Mời xe {bien_so} vào trụ sạc.")
        elif so == 3:
            try:
                bien_so = input("Nhập biển số xe rời hàng: ")
                if tram.roi_hang(bien_so):
                    print(f"Đã xóa {chuan_hoa_bien_so(bien_so)} khỏi hàng chờ.")
                else:
                    print("Không tìm thấy xe trong hàng chờ.")
            except ValueError as loi:
                print(loi)
        elif so == 4:
            uu_tien = tram.hang_uu_tien.to_list()
            thuong = tram.hang_thuong.to_list()
            print(f"Ưu tiên ({len(uu_tien)}): {noi(uu_tien)}")
            print(f"Thường ({len(thuong)}): {noi(thuong)}")
            print("Gần đây: " + noi(list(tram.gan_day)))
        elif so == 5:
            try:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số cần đặt lịch: "))
                lich.dat_lich(bien_so)
                print(f"Đã đặt lịch cho {bien_so}.")
            except ValueError as loi:
                print(loi)
        elif so == 6:
            try:
                bien_so = chuan_hoa_bien_so(input("Nhập biển số cần hủy lịch: "))
                if lich.huy_lich(bien_so):
                    print(f"Đã hủy lịch cho {bien_so}.")
                else:
                    print("Không tìm thấy lịch sạc.")
            except ValueError as loi:
                print(loi)
        elif so == 7:
            bien_so = lich.hoan_tac()
            if bien_so is None:
                print("Không có thao tác để hoàn tác.")
            else:
                print(f"Đã hoàn tác thao tác của {bien_so}.")
            print("Lịch sạc: " + noi(lich.ds_lich))
        elif so == 8:
            bien_so = lich.lam_lai()
            if bien_so is None:
                print("Không có thao tác để làm lại.")
            else:
                print(f"Đã làm lại thao tác của {bien_so}.")
            print("Lịch sạc: " + noi(lich.ds_lich))
        elif so == 9:
            try:
                kwh = int(input("Nhập số kWh: "))
                print(f"Tiền sạc {kwh} kWh: {dinh_dang_tien(tien_sac(kwh))}")
            except ValueError as loi:
                print(loi)
        elif so == 10:
            try:
                cac_n = [int(x) for x in input("Nhập các giá trị n, cách nhau bởi dấu cách: ").split()]
                print("n | list (ms) | LinkedQueue (ms) | deque (ms)")
                for dong in do_goi_het(cac_n):
                    print(f"{dong[0]} | {dong[1]} | {dong[2]} | {dong[3]}")
            except ValueError:
                print("Vui lòng nhập các số nguyên không âm.")
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 0 đến 10.")
        print()


if __name__ == "__main__":
    main()
