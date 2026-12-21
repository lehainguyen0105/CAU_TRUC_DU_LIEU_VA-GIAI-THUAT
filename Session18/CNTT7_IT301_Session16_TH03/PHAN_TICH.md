# Phân tích và thiết kế: lịch suất chiếu Galaxy

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem suất chiếu (`1` -> `1` / `2`) | `str` (`"1"` hoặc `"2"`) | Danh sách `MA \| GIO \| TEN \| GHE` (0 ghế in `Hết vé`) + `(xếp xong sau <k> lượt)`, không đổi lịch gốc | Menu phụ sai: `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` |
| Thêm suất chiếu (`2`) | `code: str`, `film: str`, `time_text: str`, `seats_text: str` | `Đã thêm suất <MA>` | `Lỗi: Mã suất trống hoặc đã có: <ma>`, `Lỗi: Tên phim không được để trống`, `Lỗi: Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`, `Lỗi: Số ghế phải là số nguyên từ 0 đến 200` |
| Đặt vé (`3`) | `code: str`, `qty_text: str` | `Đặt vé thành công. Còn <k> ghế` | `Lỗi: Số vé phải từ 1 đến 10`, `Lỗi: Không có suất <ma>`, `Lỗi: Suất <ma> chỉ còn <k> ghế` (không đổi số ghế) |
| Thoát (`4`) | `str` (`"4"`) | `Tạm biệt!` và kết thúc vòng lặp | Menu chính sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.` |

## 2. Luồng chương trình (cả menu phụ)

1. Khởi tạo `shows = make_shows()` (5 suất mẫu, giữ nguyên thứ tự nhập).
2. Lặp vô hạn:
   - Gọi `show_menu()` và đọc `choice = input("Chọn chức năng (1-4): ").strip()`.
   - Nếu `choice == "1"`:
     - In `1. Theo giờ chiếu`, `2. Theo ghế trống`, đọc `sub = input("Xếp theo (1-2): ").strip()`.
     - Nếu `sub == "1"` -> `mode = "gio"`; nếu `sub == "2"` -> `mode = "ghe"`; ngược lại in `Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.` rồi `continue`.
     - Gọi `ordered, passes = sort_shows(shows, mode)`, in từng dòng (`Hết vé` nếu ghế bằng `0`) và `(xếp xong sau <passes> lượt)`.
   - Nếu `choice == "2"`:
     - Nhập `code`, `film`, `time_text`, `seats_text`; gọi `add_show(...)`. Thành công in `Đã thêm suất <ma>`, lỗi `ValueError` in `Lỗi: <msg>`.
   - Nếu `choice == "3"`:
     - Nhập `code`, `qty_text`; gọi `book(...)`. Thành công in `Đặt vé thành công. Còn <k> ghế`, lỗi `ValueError` in `Lỗi: <msg>`.
   - Nếu `choice == "4"`:
     - In `Tạm biệt!` và `break`.
   - Ngược lại:
     - In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`.

## 3. Hàm so sánh cho hai cách xếp

Đặt `code_a = a[0].strip().upper()`, `code_b = b[0].strip().upper()`:
- Theo giờ chiếu (`mode == "gio"`): `a` đứng trước `b` khi `(a[2], code_a) < (b[2], code_b)` (giờ tăng dần, cùng giờ theo mã A-Z).
- Theo ghế trống (`mode == "ghe"`): `a` đứng trước `b` khi `(-a[3], code_a) < (-b[3], code_b)` (ghế trống giảm dần, cùng ghế theo mã A-Z).

## 4. Bubble sort có cờ: giải thuật, lưu đồ, chạy tay

### Giải thuật
1. Sao chép sâu nhẹ `rows = [list(x) for x in shows]`. Nếu rỗng trả `([], 0)`; nếu 1 phần tử trả `(rows, 1)`.
2. Khởi tạo `passes = 0`.
3. Lặp `i` từ `0` đến `n - 2`:
   - `passes += 1`, `swapped = False`.
   - Lặp `j` từ `0` đến `n - 2 - i`:
     - Nếu `comes_before(rows[j + 1], rows[j], mode)` thì đổi chỗ `rows[j], rows[j + 1]` và đặt `swapped = True`.
   - Nếu `not swapped` thì `break`.
4. Trả về `rows, passes`.

### Lưu đồ
```text
[Bắt đầu] -> Copy rows -> n == 0? --Có--> Trả ([], 0)
                 | Không
           passes = 0, i = 0
                 v
         [i < n - 1?] --Không--> Trả (rows, passes)
                 | Có
       passes += 1, swapped = False
                 v
         [j = 0 .. n - 2 - i]
         đổi chỗ nếu rows[j+1] trước rows[j]
         (đặt swapped = True)
                 v
           [swapped?] --Không--> break -> Trả (rows, passes)
                 | Có
               i += 1