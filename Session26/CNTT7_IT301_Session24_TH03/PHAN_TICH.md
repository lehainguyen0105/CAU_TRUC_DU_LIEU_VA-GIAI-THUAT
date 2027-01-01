# Phân tích và thiết kế: đối chiếu lời giải ở kho J&T Express

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Chạy thử một lô | Chuỗi số `1..1000` (tối đa 30, rỗng -> `[]`) | `Lô <list>: vét cạn <a> \| bản nhanh <b> \| bản viết lại <c>` | `Lỗi: Khối lượng phải là số nguyên từ 1 đến 1000: <chữ>`, `Lỗi: Một lô có tối đa 30 kiện` |
| 2. Đối chiếu bản nhanh | Hạt giống `0..9999`, số lô `1..5000` | `Hạt giống <s>, <r> lô, khối lượng 1 đến <m>: bản nhanh ...` | `Lỗi: Hạt giống phải là số nguyên từ 0 đến 9999`, `Lỗi: Số lô phải là số nguyên từ 1 đến 5000` |
| 3. Đối chiếu bản viết lại | Hạt giống `0..9999`, số lô `1..5000` | `Hạt giống <s>, <r> lô, khối lượng 1 đến <m>: bản viết lại khớp cả <r> lô` | Tương tự chức năng 2 |
| 4. Đổi khối lượng lớn nhất | Số nguyên `1..1000` | `Các lô sinh ra có khối lượng từ 1 đến <m>` | `Lỗi: Khối lượng lớn nhất phải là số nguyên từ 1 đến 1000` |
| 5. Thoát | Lựa chọn `5` | `Tạm biệt!` | Dừng vòng lặp sạch |
| Menu sai | Khác `1..5` | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `max_value = 3` và lặp `show_menu()` với `match choice`.
2. Nhánh `1`: `parse_weights` -> gọi `second_brute`, `second_fast`, `second_new` trên bản sao -> in kết quả.
3. Nhánh `2` / `3`: `show_compare` (bắt `ValueError` in `Lỗi: ...`).
4. Nhánh `4`: `parse_number` cập nhật `max_value` -> in phạm vi mới.
5. Nhánh `5`: in `Tạm biệt!` và `break`.

## 3. Chạy tay second_fast trên lô 5 5 3

| Kiện | first | second | Nhánh đã chạy |
|---|---|---|---|
| Khởi tạo | 5 | None | `weights[0]`, `None` |
| 5 | 5 | None | `elif` -> `if value != first:` bỏ qua (vì `5 == 5`) |
| 3 | 5 | 3 | `elif second is None or value > second:` gán `second = 3` |

Dòng mã làm sai: `if value != first: second = value` trong `second_fast` — khi gặp kiện bằng đúng `first`, nó bỏ qua cập nhật `second` nên trả `3` thay vì `5`.

## 4. Thiết kế second_new

- Khởi tạo `first = None`, `second = None`.
- Khi `first is None or value >= first`: đẩy `second = first`, gán `first = value`. Kiện bằng khối lượng lớn nhất đi vào nhánh này để giữ đúng bản sao thứ hai của kỷ lục.
- Ngược lại, nếu `second is None or value > second`: gán `second = value`.
- Độ phức tạp: thời gian $O(n)$, bộ nhớ phụ $O(1)$, không sửa `weights`.

## 5. Hạt giống và phạm vi giá trị

- Hạt giống giúp tái lập chính xác cùng tập lô giữa các lần chạy để xác minh đã sửa đúng lỗi.
- Phạm vi hẹp (`1..3`) làm giá trị trùng nhau thường xuyên nên lộ lỗi `second_fast` rất nhanh; phạm vi `1..1000` hiếm khi trùng trong 200 lô nên dễ tạo cảm giác "khớp cả 200 lô".

| Hạt giống | Số lô | Phạm vi | Bản nhanh sai mấy lô | Lô sai đầu tiên |
|---|---|---|---|---|
| 7 | 200 | 1 đến 3 | 63 | Lô 9: `[3, 1, 3, 3, 2]` |
| 8 | 200 | 1 đến 3 | 71 | Lô 6: `[3, 1, 2, 3, 1, 2]` |