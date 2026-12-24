# Phân tích và thiết kế: bảng kê bưu phẩm Viettel Post

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các bưu cục | Không nhập thêm (`offices`: `list[tuple[str, list]]`) | Các dòng `1. Cầu Giấy: 3 bưu phẩm`, `2. Hà Đông: 2 bưu phẩm`, `3. Long Biên: 3 bưu phẩm` | Bưu cục rỗng in `0 bưu phẩm`; không làm đổi `offices` |
| 2. Nhận bưu phẩm | `office_text` (`str`), `code` (`str`), `time_text` (`str`) | `Đã nhận <mã> tại bưu cục <tên>` (chuẩn hóa hoa, thêm vào cuối bưu cục) | Kiểm tra theo thứ tự sau `Lỗi: `: số bưu cục `1..k` -> mã `VP`+4 số -> trùng mã -> giờ `06:00..21:00` -> giờ sớm hơn bưu phẩm cuối (`<giờ>`) |
| 3. Xem bảng kê chung | Không nhập thêm (`offices`) | Các dòng `1. 06:55 \| VP1003` và `Tổng <n> bưu phẩm, <c> phép so sánh` | Rỗng/mọi bưu cục rỗng trả `([], 0)`; 1 bưu cục trả list mới; cùng giờ ưu tiên bưu cục trước; không sửa `offices` |
| 4. Xem trong khung giờ | `start_text` (`str`), `end_text` (`str`) | Các dòng `1. ...` trong khung giờ `[start, end]` | Khung giờ ngược báo `Lỗi: Giờ bắt đầu không được muộn hơn giờ kết thúc`; không có in `Không có bưu phẩm trong khung giờ này` |
| 5. Thoát | Lựa chọn `5` | `Tạm biệt!` và thoát vòng lặp | Chọn sai menu in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` rồi quay lại menu |

## 2. Luồng chương trình

1. Khởi tạo `offices = make_offices()` (3 bưu cục mẫu: Cầu Giấy, Hà Đông, Long Biên).
2. Vào vòng lặp: gọi `show_menu()`, đọc `choice = input("Chọn chức năng (1-5): ").strip()`.
3. Nếu `choice == "1"`: in từng bưu cục kèm số lượng bưu phẩm.
4. Nếu `choice == "2"`: đọc bưu cục, mã, giờ; gọi `add_parcel(...)`, bắt `ValueError` in `Lỗi: <thông báo>`, thành công in `Đã nhận <mã> tại bưu cục <tên>`.
5. Nếu `choice == "3"`: gọi `merge_all(offices)`, in bằng `show_rows(...)` và dòng `Tổng <n> bưu phẩm, <c> phép so sánh`.
6. Nếu `choice == "4"`: đọc giờ bắt đầu/kết thúc; gọi `in_window(...)`, bắt `ValueError` in `Lỗi: <thông báo>`, rỗng thì in `Không có bưu phẩm trong khung giờ này`, ngược lại gọi `show_rows(...)`.
7. Nếu `choice == "5"`: in `Tạm biệt!` và `break`.
8. Khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Trộn lần lượt: giải thuật, lưu đồ, chạy tay

### Giải thuật `merge_all(offices)`
1. Khởi tạo `result = []`, `total_comparisons = 0`.
2. Với mỗi `(_, parcels)` trong `offices`:
   - Gọi `result, comp = merge_two(result, parcels)` (hai con trỏ, không sửa `result` hay `parcels`).
   - Cộng `total_comparisons += comp`.
3. Trả về `(result, total_comparisons)`.

### Lưu đồ
```text
[Bắt đầu]
   |
   v
result = [], total = 0
   |
   v
Còn bưu cục trong offices? --Không--> [Trả result, total]
   | Có
   v
result, comp = merge_two(result, parcels)
total += comp
   |
   +---- quay lại kiểm tra vòng lặp