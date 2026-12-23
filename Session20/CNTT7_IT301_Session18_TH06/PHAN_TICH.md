# Phân tích và thiết kế: danh sách chờ nâng hạng Vietnam Airlines

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh sách ưu tiên | Không nhập thêm (`waitlist`: `list[tuple]` 5 trường) | Các dòng `1. VN1003 Chi \| Bạch kim \| 150000 điểm \| 07:20` theo thứ tự ưu tiên | Bẫy 1: tra `TIER_RANK`, không so chuỗi tên hạng; Bẫy 2: bằng nhau xét mã tăng dần; Bẫy 3: không sửa `waitlist` gốc |
| 2. Thêm hành khách chờ | `code` (`str`), `name` (`str`), `tier_text` (`str`), `points_text` (`str`/`int`), `time_text` (`str`) | `Đã thêm <mã>` (chuẩn hóa hoa, thêm vào cuối `waitlist`) | Kiểm tra đúng thứ tự sau `Lỗi: `: mã `VN`+4 số -> trùng mã -> tên trống -> hạng thẻ (`Bạch kim, Vàng, Titan, Bạc, Thường`) -> điểm `0..10000000` -> giờ `HH:MM` |
| 3. Cấp ghế Thương gia | `seats_text` (`str`/`int`) số ghế trống `k` | `Được nâng hạng:`, danh sách `k` người đầu, `Còn <n> hành khách chờ` | Bẫy 4: trống báo `Lỗi: Danh sách chờ đang trống`; `k` sai báo `Lỗi: Số ghế phải từ 1 đến <n>`; người còn lại giữ thứ tự đăng ký gốc |
| 4. Thoát | Lựa chọn `4` | `Tạm biệt!` và thoát vòng lặp | Chọn sai menu in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` rồi tiếp tục |

## 2. Luồng chương trình

1. Khởi tạo `waitlist = make_waitlist()` (7 hành khách mẫu).
2. Vào vòng lặp menu: in menu chính, đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
3. Nếu `choice == "1"`: gọi `priority_list(waitlist)` (không sửa gốc) rồi in bằng `show_rows(...)`.
4. Nếu `choice == "2"`: đọc 5 trường, gọi `add_passenger(...)`; gặp `ValueError` thì in `Lỗi: <thông báo>`, thành công thì in `Đã thêm <mã>`.
5. Nếu `choice == "3"`: đọc số ghế, gọi `upgrade(...)`; gặp `ValueError` thì in `Lỗi: <thông báo>`, thành công thì in `Được nâng hạng:`, danh sách được cấp và `Còn <n> hành khách chờ`.
6. Nếu `choice == "4"`: in `Tạm biệt!` và `break`.
7. Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` và quay lại bước 2.

## 3. Khóa tuple, chạy tay

Khóa xếp hạng trong `priority_list`: `(TIER_RANK[row[2]], -row[3], row[4], row[0])`. Python so sánh từng phần tử theo thứ tự từ trái sang phải (tăng dần):
- `TIER_RANK[row[2]]`: hạng cao có rank nhỏ hơn (`0` -> `4`), đứng trước.
- `-row[3]`: đổi dấu điểm để điểm cao có giá trị âm nhỏ hơn, đứng trước.
- `row[4]`: giờ check-in `"HH:MM"` tăng dần (sớm trước).
- `row[0]`: mã hành khách tăng dần (phá hòa cuối).

Chạy tay trên 7 hành khách mẫu:

| Thứ tự | Hành khách | Khóa tuple |
|---|---|---|
| 1 | `VN1003` Chi | `(0, -150000, "07:20", "VN1003")` |
| 2 | `VN1007` Khánh | `(1, -120000, "07:05", "VN1007")` |
| 3 | `VN1004` Dũng | `(1, -88000, "06:30", "VN1004")` |
| 4 | `VN1002` Bình | `(1, -88000, "06:55", "VN1002")` |
| 5 | `VN1005` Giang | `(2, -61000, "06:10", "VN1005")` |
| 6 | `VN1001` An | `(3, -52000, "06:40", "VN1001")` |
| 7 | `VN1006` Hà | `(4, 0, "06:05", "VN1006")` |

## 4. Hai cách làm sai và kết quả sai

- **So tên hạng thẻ như chuỗi (`row[2]`):** Xếp theo bảng chữ cái/Unicode thay vì thứ bậc nghiệp vụ, khiến `"Bạc"` / `"Thường"` bị lẫn lộn với `"Bạch kim"` / `"Vàng"` (ví dụ `VN1001` Bạc hoặc `VN1006` Thường có thể bị đẩy lên trước `VN1007` Vàng).
- **Dùng khóa `(hạng, điểm, giờ)` kèm `reverse=True`:** Đảo ngược toàn bộ tiêu chí thay vì chỉ giảm dần điểm; giờ check-in bị đảo thành muộn trước sớm (ví dụ giữa `VN1004` `06:30` và `VN1002` `06:55`, `VN1002` bị đẩy lên trước), đồng thời mã hành khách cũng bị đảo ngược.

## 5. Big-O

- **`priority_list(waitlist)`:** Thời gian $O(n \log n)$ (Timsort của `sorted()`), không gian phụ $O(n)$ cho danh sách mới và khóa tạm.
- **`upgrade(waitlist, seats_text)`:** Thời gian $O(n \log n)$ do gọi `priority_list` để lấy `k` người đầu, cộng $O(n)$ lọc phần còn lại; không gian phụ $O(n)$.
- **Tra cứu `TIER_RANK` là $O(1)$:** `TIER_RANK` là `dict` ánh xạ tên hạng sang chỉ số nguyên qua bảng băm, tra cứu trung bình $O(1)$ không phụ thuộc số lượng hạng thẻ.