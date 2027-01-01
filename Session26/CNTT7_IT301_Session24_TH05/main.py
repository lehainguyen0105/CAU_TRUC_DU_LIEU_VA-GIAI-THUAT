"""Chương trình menu dòng lệnh phân tích bảng số đo của Viettel. Chạy: python main.py"""
from bang_do import make_rows, show_time, add_measure, ratios, average_ratio, guess, spread, predict


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL - BẢNG SỐ ĐO HÀM TRA CƯỚC =====")
    print("1. Xem bảng số đo")
    print("2. Thêm số đo")
    print("3. Kết luận độ phức tạp")
    print("4. Dự đoán thời gian")
    print("5. Xóa bảng để đo hàm khác")
    print("6. Thoát")


def main():
    """Vòng lặp menu: đọc lựa chọn 1-6; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    rows = make_rows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-6): ").strip()

        match choice:
            case "1":
                rs = ratios(rows)
                for idx, (n, ms) in enumerate(rows, start=1):
                    ratio_text = "-" if idx == 1 else f"{rs[idx - 2]:.2f}"
                    print(f"{idx}. n = {n} | {show_time(ms)} | tỉ lệ {ratio_text}")
                print(f"Có {len(rows)} dòng số đo")

            case "2":
                raw = input("Nhập số đo (n thời gian_ms): ")
                try:
                    n, ms = add_measure(rows, raw)
                except ValueError as err:
                    print(f"Lỗi: {err}")
                    continue
                print(f"Đã thêm dòng {len(rows)}: n = {n}, {show_time(ms)}")

            case "3":
                try:
                    avg = average_ratio(rows)
                    diff = spread(rows)
                except ValueError as err:
                    print(f"Lỗi: {err}")
                    continue
                print(f"Tỉ lệ trung bình {avg:.2f}: {guess(avg)}")
                if diff > 0.5:
                    print(f"Cảnh báo: các tỉ lệ chênh nhau {diff:.2f}, nên đo lại")

            case "4":
                raw = input("Kích thước dự đoán: ")
                try:
                    target_n, doubles, pred_ms = predict(rows, raw)
                    avg = average_ratio(rows)
                except ValueError as err:
                    print(f"Lỗi: {err}")
                    continue
                print(
                    f"Dự đoán n = {target_n}: {show_time(pred_ms)} "
                    f"(tỉ lệ trung bình {avg:.2f}, gấp đôi {doubles} lần)"
                )

            case "5":
                rows.clear()
                print("Đã xóa bảng số đo")

            case "6":
                print(f"Bảng có {len(rows)} dòng số đo. Tạm biệt!")
                break

            case _:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.")


if __name__ == "__main__":
    main()
