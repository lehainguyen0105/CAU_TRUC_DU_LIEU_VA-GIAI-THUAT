# Phân tích lỗi: xem lịch sử đơn hàng theo trang

## 1. Công thức số trang

| Số đơn | n_orders // size | Số trang đúng |
|---|---|---|
| 6 | 2 | 2 |
| 7 | 2 | 3 |
| 0 | 0 | 0 |

Công thức làm tròn lên: `(n_orders + size - 1) // size` (nếu `n_orders <= 0` hoặc `size <= 0` thì trả về `0`).

## 2. start của trang 1 và công thức đúng
- Với trang 1 (`page = 1`), mã hiện tại tính `start = 1 * 3 = 3` (bỏ qua 3 đơn đầu tiên ở vị trí `0, 1, 2`).
- Trong `newest_first`, đơn mới nhất nằm ở **vị trí đầu tiên (chỉ số `0`)**.
- **Công thức đúng:** Do trang đánh số từ 1 nên trang `page` đã đi qua `page - 1` trang trước đó: `start = (page - 1) * size`.

## 3. Vì sao trang 0 hiện đơn; điều kiện cần kiểm tra
- **Vì sao trang 0 hiện đơn:** Khi truyền `page = 0`, công thức cũ tính `start = 0 * 3 = 0`, vô tình lấy đúng 3 đơn đầu tiên của `newest_first` (`['DH8007', 'DH8006', 'DH8005']`).
- **Điều kiện cần kiểm tra:** Trước khi lấy đơn, cần kiểm tra trang hợp lệ (`1 <= page <= total_pages(len(orders), size)` và `size > 0`). Nếu không hợp lệ thì trả về ngay danh sách rỗng `[]`.

## 4. Bộ nhớ phụ của orders[::-1]
- Với khách hàng có 50.000 đơn, lát cắt `orders[::-1]` tạo thêm một danh sách bản sao mới gồm **50.000 phần tử**.
- Độ phức tạp không gian (bộ nhớ phụ) của hàm `get_page` hiện tại là **O(n)** (với `n` là tổng số đơn hàng).

## 5. Vị trí đơn mới nhất của trang page; chạy tay trang 2
- Trong danh sách gốc `orders` (gồm `n` đơn xếp từ cũ đến mới), đơn mới nhất của cả danh sách nằm ở chỉ số `n - 1`. Trước trang `page` có `(page - 1) * size` đơn mới hơn, nên đơn mới nhất của trang `page` nằm ở vị trí: `start_idx = n - 1 - (page - 1) * size`.
- Chạy tay với trang 2 (`n = 7`, `page = 2`, `size = 3` $\rightarrow$ `start_idx = 3`, `end_idx = 0`):

| Lượt | i | Đơn thêm vào kết quả |
|---|---|---|
| 1 | 3 | DH8004 |
| 2 | 2 | DH8003 |
| 3 | 1 | DH8002 |

## 6. Bảng độ phức tạp

| | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Trước khi sửa | O(n) | O(n) |
| Sau khi sửa | O(size) | O(size) |