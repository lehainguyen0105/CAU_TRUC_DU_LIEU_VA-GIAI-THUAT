# Phân tích và thiết kế: bảng số đo hàm tra cước Viettel

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem bảng số đo | Lựa chọn `1` (`str`) | `<k>. n = <n> \| <thời gian> \| tỉ lệ <r>` và `Có <n> dòng số đo` | Bảng rỗng: `Có 0 dòng số đo` |
| 2. Thêm số đo | `<n> <ms>` (`str`, cho phép dấu phẩy thập phân) | `Đã thêm dòng <k>: n = <n>, <thời gian>` | `Lỗi: Số đo gồm kích thước và thời gian (ms)`, `Lỗi: Kích thước phải là số nguyên từ 1 đến 100000000`, `Lỗi: Thời gian phải là số lớn hơn 0 và không quá 3600000`, `Lỗi: Kích thước phải gấp đôi dòng trước: cần <n>` |
| 3. Kết luận độ phức tạp | Lựa chọn `3` (`str`) | `Tỉ lệ trung bình <r>: <kết luận>` (+ `Cảnh báo: các tỉ lệ chênh nhau <d>, nên đo lại` nếu `spread > 0.5`) | `Lỗi: Cần ít nhất 3 dòng số đo` |
| 4. Dự đoán thời gian | Kích thước `n` (`str`) | `Dự đoán n = <n>: <thời gian> (tỉ lệ trung bình <r>, gấp đôi <j> lần)` | `Lỗi: Cần ít nhất 3 dòng số đo`, `Lỗi: Kích thước dự đoán phải bằng <n> nhân 2, 4, 8, ...` |
| 5. Xóa bảng | Lựa chọn `5` (`str`) | `Đã xóa bảng số đo` | Làm rỗng bảng để đo hàm khác |
| 6. Thoát | Lựa chọn `6` (`str`) | `Bảng có <n> dòng số đo. Tạm biệt!` | Dừng vòng lặp sạch |
| Nhập menu sai | Khác `1..6` (`str`) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` |

## 2. Luồng chương trình

1. Khởi tạo `rows = make_rows()`.
2. Vòng lặp `show_menu()` -> đọc `choice` (đã `.strip()`) và rẽ nhánh `match choice`:
   - `"1"`: gọi `ratios(rows)`, in từng dòng (`-` cho dòng đầu, `:.2f` cho các dòng sau) và `Có <n> dòng số đo`.
   - `"2"`: đọc chuỗi số đo, gọi `add_measure(rows, raw)`; nếu `ValueError` thì in `Lỗi: <thông báo>`, không đổi bảng.
   - `"3"`: gọi `average_ratio(rows)` và `spread(rows)`; nếu `ValueError` thì in `Lỗi: <thông báo>`, ngược lại in kết luận và cảnh báo nếu `diff > 0.5`.
   - `"4"`: đọc kích thước dự đoán, gọi `predict(rows, raw)` và `average_ratio(rows)`; nếu `ValueError` thì in `Lỗi: <thông báo>`, ngược lại in dự đoán.
   - `"5"`: gọi `rows.clear()`, in `Đã xóa bảng số đo`.
   - `"6"`: in `Bảng có <n> dòng số đo. Tạm biệt!` và thoát vòng lặp.
   - `_`: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.`.

## 3. Chạy tay dữ liệu mẫu

| n | Thời gian (ms) | Tỉ lệ so với dòng trước |
|---|---|---|
| 1000 | 2.1 | - |
| 2000 | 8.3 | `8.3 / 2.1 = 3.9524` (`3.95`) |
| 4000 | 33.5 | `33.5 / 8.3 = 4.0361` (`4.04`) |
| 8000 | 133.0 | `133.0 / 33.5 = 3.9701` (`3.97`) |

Tỉ lệ trung bình: `(3.9524 + 4.0361 + 3.9701) / 3 = 3.9862` (`3.99`)  
Kết luận: `O(n²)`  
Dự đoán 16.000 (`j = 1`): `133.0 * (3.9862 ** 1) = 530.2 ms`  
Dự đoán 64.000 (`j = 3`): `133.0 * (3.9862 ** 3) = 8424.0 ms` (`8.4 giây`)

## 4. Tỉ lệ và nhóm độ phức tạp

- Khi $n$ tăng gấp đôi, với hàm bậc hai $T(n) \approx c \cdot n^2$, tỉ lệ $\frac{T(2n)}{T(n)} \approx \frac{c(2n)^2}{c n^2} = 4$ (nằm trong khoảng `[3.0, 6.0)` nên `guess` kết luận `O(n²)`).
- Các mốc của `guess`:
  - `< 1.5`: `O(1)` hoặc `O(log n)`
  - `1.5` đến `< 3.0`: `O(n)` hoặc `O(n log n)`
  - `3.0` đến `< 6.0`: `O(n²)`
  - `>= 6.0`: `O(n³)` hoặc lớn hơn

## 5. Vì sao số đo dao động và cách giảm

- Không kết luận từ một số đo vì lần chạy đơn lẻ có thể rơi vào best case, thoát sớm, cold cache hoặc bị ngắt bởi hệ điều hành.
- Ba nguyên nhân làm tỉ lệ dao động và cách giảm:
  1. **Tải nền / tiến trình khác trên máy:** đóng ứng dụng nặng, chạy nhiều lần lặp (`repeat`) và lấy giá trị nhỏ nhất (`min`).
  2. **Turbo boost / tiết kiệm điện CPU:** cố định chế độ hiệu năng và chạy warm-up trước khi đo.
  3. **Cache CPU / garbage collection:** chuẩn bị dữ liệu ngoài vùng bấm giờ, giữ kích thước đầu vào đồng nhất giữa các lần đo.