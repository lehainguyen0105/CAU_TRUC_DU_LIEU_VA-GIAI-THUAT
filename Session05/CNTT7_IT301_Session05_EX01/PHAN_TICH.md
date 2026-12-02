 # Phân tích và thiết kế: thẻ thành viên Highlands

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lịch sử & điểm | Chọn `"1"` (`str`) | In từng dòng `<stt>. <tiền>đ`, cuối cùng in `Điểm: <p> - Hạng: <hạng>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 2. Thêm hóa đơn | Số tiền (`str` -> `int` từ `1.000` đến `5.000.000`) | `Đã thêm hóa đơn <tiền>. Điểm mới: <p>.` (dưới `10.000đ` được `0` điểm; đủ `10.000đ` được `1` điểm) | Sai kiểu hoặc ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000 đến 5.000.000` |
| 3. Đếm hóa đơn lớn | Ngưỡng tiền (`str` -> `int > 0`) | `Có <k> hóa đơn từ <ngưỡng> trở lên.` (lịch sử rỗng trả về `0`) | Sai kiểu hoặc `<= 0`: `Lỗi: Ngưỡng phải là số nguyên dương` |
| 4. Hóa đơn lớn nhất | Chọn `"4"` (`str`) | `Hóa đơn lớn nhất: <tiền>` | Lịch sử rỗng: `Chưa có hóa đơn nào.` |
| 5. Thoát & Menu chính | Lựa chọn (`str`) | Chọn `"5"`: in `Cảm ơn quý khách. Hẹn gặp lại!` rồi thoát | Chọn ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo danh sách hóa đơn mẫu bằng `bills = make_bills()`.
2. Chạy vòng lặp `while True`:
   - Gọi `show_menu()` để in menu 5 chức năng và đọc lựa chọn `choice` từ bàn phím.
   - **Chọn `1`:** Gọi `show_history(bills)`. Nếu `bills` rỗng thì in `"Chưa có hóa đơn nào."`; ngược lại in lần lượt từng hóa đơn kèm số thứ tự, tính tổng điểm qua `total_points(bills)` và hạng thẻ qua `tier(points)`.
   - **Chọn `2`:** Nhập số tiền, gọi `add_bill(bills, raw_amount)` trong khối `try...except ValueError`. Hợp lệ thì thêm vào cuối `bills` và in điểm mới; sai thì in thông báo lỗi, không làm sập chương trình.
   - **Chọn `3`:** Nhập ngưỡng tiền. Nếu không phải số nguyên dương thì báo lỗi; hợp lệ thì gọi `count_big(bills, threshold)` và in số lượng hóa đơn từ ngưỡng trở lên.
   - **Chọn `4`:** Gọi `largest(bills)`. Nếu kết quả là `None` (rỗng) thì báo `"Chưa có hóa đơn nào."`; ngược lại in hóa đơn lớn nhất.
   - **Chọn `5`:** In `"Cảm ơn quý khách. Hẹn gặp lại!"` và `break` để thoát vòng lặp.
   - **Nhập khác `1`–`5`:** In `"Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."` và quay lại đầu vòng lặp.

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `total_points` | `not bills` (rỗng) -> trả về `0` | `(bills[0] // 10000) + total_points(bills[1:])` | Mỗi lần gọi cắt bỏ 1 phần tử đầu (`bills[1:]`), độ dài list giảm 1 nên chắc chắn về rỗng. |
| `count_big` | `not bills` (rỗng) -> trả về `0` | `(1 if bills[0] >= threshold else 0) + count_big(bills[1:], threshold)` | Độ dài list giảm 1 sau mỗi lần gọi nên luôn chạm điều kiện dừng `not bills`. |
| `largest` | `not bills` -> `None`; `len(bills) == 1` -> `bills[0]` | So sánh `bills[0]` với `largest(bills[1:])` và lấy số lớn hơn | Với list >= 2 phần tử, mỗi lần gọi truyền `bills[1:]` làm kích thước giảm 1 cho tới khi còn 1 phần tử. |

Chuỗi lời gọi của `total_points([45000, 120000, 59000])`:

```text
total_points([45000, 120000, 59000])
= (45000 // 10000) + total_points([120000, 59000])
= 4 + (120000 // 10000) + total_points([59000])
= 4 + 12 + (59000 // 10000) + total_points([])
= 4 + 12 + 5 + 0
= 21