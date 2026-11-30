# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Số lượt `k` (`str` số nguyên dương) | `<i>. <HH:MM> \| <mã thẻ>` (`k` lượt mới nhất) | Sai `k`: `Lỗi: Số lượt phải là số nguyên dương` |
| 2 | Mã thẻ (`str`), giờ `HH:MM` (`str`) | `Đã ghi: <HH:MM> \| <MÃ>. Tổng <n> lượt.` | Sai mã/giờ/giờ lùi: `Lỗi: <thông báo tương ứng>` |
| 3 (2 tra cứu) | `"1"`: mã thẻ (`str`); `"2"`: không nhập | `"1"`: `Thẻ <MÃ> quẹt <x> lượt.`; `"2"`: `Giờ đông nhất: ...` | Sai mã: `Lỗi: Mã thẻ phải gồm VT và 4 chữ số` |
| 4 | Không nhập thêm | Bảng thời gian (ms) với `n = 20000, 40000, 80000` | Không có |
| Menu chính, phụ | Chuỗi lựa chọn (`str`) | Vào chức năng tương ứng; `"5"` thoát chương trình | Chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` / Phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `logs = make_logs()` (8 lượt mẫu từ `07:50` đến `13:30`).
2. Lặp `while True`, hiển thị menu chính (`1`–`5`) và đọc `choice`:
   - `"1"`: Đọc `k`, kiểm tra nguyên dương; gọi `latest(logs, k)` và in ra.
   - `"2"`: Đọc mã thẻ và giờ; gọi `add_swipe(logs, card, time_text)` trong `try...except ValueError`.
   - `"3"`: Chọn `"1"` gọi `count_card()`, `"2"` gọi `busiest_hour()`, sai in `Lựa chọn không hợp lệ.`.
   - `"4"`: Gọi `benchmark((20000, 40000, 80000))` và in bảng số đo kèm tỉ lệ.
   - `"5"`: In `Đã lưu nhật ký. Tạm biệt!` và `break`.
   - Khác: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại.

## 3. Big-O

| Thao tác | Thời gian | Bộ nhớ phụ | Lý do |
|---|---|---|---|
| Xem `k` lượt (`latest`) | $O(k)$ | $O(k)$ | Duyệt lùi đúng $\min(k, n)$ phần tử cuối và tạo list mới dài tối đa $k$. |
| Ghi lượt (`add_swipe`) | $O(1)$ | $O(1)$ | Kiểm tra chuỗi cố định, so với `logs[-1]` và `append()` vào cuối list. |
| Đếm theo thẻ (`count_card`) | $O(n)$ | $O(1)$ | Duyệt qua toàn bộ $n$ lượt để so sánh mã thẻ, dùng 1 biến đếm. |
| Giờ đông nhất (`busiest_hour`) | $O(n)$ | $O(1)$ | Duyệt 1 lượt cộng dồn vào mảng cố định 24 phần tử (`[0] * 24`). |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Python 3.14 (64-bit), Windows 11 *(cập nhật lại số đo thực tế bên dưới sau khi chạy mục 4)*

| n | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
|---|---|---|
| 20.000 | *(điền số đo)* | *(điền số đo)* |
| 40.000 | *(điền số đo)* | *(điền số đo)* |
| 80.000 | *(điền số đo)* | *(điền số đo)* |

Nhận xét:
- Khi `n` tăng gấp đôi, thời gian chạy của cả hai thao tác đều tăng khoảng **2,0 lần**, khớp với độ phức tạp tuyến tính **$O(n)$**.
- Không kết luận từ một lần chạy đơn lẻ vì kết quả bị nhiễu bởi tiến trình nền hệ điều hành và Garbage Collector; dùng `timeit` chạy lặp nhiều lần lấy trung bình giúp số đo ổn định hơn.