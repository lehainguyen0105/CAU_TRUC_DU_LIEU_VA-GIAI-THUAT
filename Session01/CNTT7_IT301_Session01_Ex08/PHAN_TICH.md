# Phân tích lỗi bài toán phân trang (Session 01 - Ex 08)

## 1. Lỗi tính tổng số trang (`total_pages`)
* Với 7 đơn và 3 đơn mỗi trang, phép chia lấy nguyên `7 // 3` bằng `2`. Phép chia này tự động làm tròn xuống nên làm mất 1 đơn lẻ ở trang cuối cùng.
* **Công thức làm tròn lên dùng phép tính số nguyên:** `(n_orders + size - 1) // size` *(nếu `n_orders <= 0` hoặc `size <= 0` thì trả về `0`)*.
* **Kiểm tra:**
  * 6 đơn: `(6 + 3 - 1) // 3 = 8 // 3 = 2` trang.
  * 7 đơn: `(7 + 3 - 1) // 3 = 9 // 3 = 3` trang.
  * 0 đơn: `(0 + 3 - 1) // 3 = 2 // 3 = 0` trang.

## 2. Lỗi tính sai vị trí bắt đầu (`start`)
* Với `page = 1`, mã hiện tại tính `start = 1 * 3 = 3` (nhảy cóc qua 3 đơn đầu tiên ở chỉ số `0, 1, 2`).
* Trong danh sách `newest_first`, đơn mới nhất nằm ở **vị trí đầu tiên (chỉ số `0`)**.
* **Cách sửa:** Số trang đánh số từ 1 nên trang `page` đã đi qua `page - 1` trang trước đó. Công thức đúng là: `start = (page - 1) * size`.

## 3. Lỗi trang 0 vẫn hiển thị đơn hàng
* Khi truyền `page = 0`, công thức cũ tính `start = 0 * 3 = 0`, vô tình lấy đúng 3 đơn đầu tiên của `newest_first` (`['DH8007', 'DH8006', 'DH8005']`).
* **Điều kiện cần kiểm tra trước khi lấy đơn:** Kiểm tra số trang hợp lệ (`1 <= page <= total_pages(len(orders), size)` và `size > 0`). Nếu không hợp lệ thì trả về danh sách rỗng `[]`.

## 4. Lỗi tốn bộ nhớ phụ với `orders[::-1]`
* Với khách hàng có 50.000 đơn, lát cắt `orders[::-1]` tạo thêm một danh sách bản sao mới gồm **50.000 phần tử**.
* Độ phức tạp không gian (bộ nhớ phụ) của hàm `get_page` hiện tại là **O(n)** (với `n` là tổng số đơn hàng).

## 5. Cách truy xuất trực tiếp trên `orders` (chỉ tạo list tối đa `size` phần tử)
* Danh sách gốc `orders` có `n` phần tử xếp từ cũ đến mới (đơn mới nhất nằm ở cuối tại chỉ số `n - 1`).
* Trước trang `page` đã có `(page - 1) * size` đơn mới hơn. Do đó, đơn mới nhất của trang `page` nằm ở vị trí:
  * `start_idx = n - 1 - (page - 1) * size`
  * Chỉ số dừng (lấy lùi về trước tối đa `size` phần tử, không vượt quá đầu danh sách): `end_idx = max(-1, start_idx - size)`
* **Chạy tay với `page = 2` (7 đơn, `size = 3`):**
  * `n = 7`, `page = 2`, `size = 3`.
  * `start_idx = 7 - 1 - (2 - 1) * 3 = 6 - 3 = 3` (tương ứng `orders[3] = 'DH8004'`).
  * `end_idx = max(-1, 3 - 3) = 0`.
  * Duyệt `i` lùi từ `3` về `1` (`range(3, 0, -1)`): lấy lần lượt `orders[3]`, `orders[2]`, `orders[1]` -> kết quả là `['DH8004', 'DH8003', 'DH8002']`.

## 6. Bảng so sánh độ phức tạp của `get_page`
*(Với `n` là tổng số đơn hàng, `size` là số đơn mỗi trang)*

| Tiêu chí | Trước khi sửa | Sau khi sửa |
| :--- | :---: | :---: |
| **Thời gian (Time)** | O(n) *(sao chép và đảo ngược cả n đơn)* | O(size) *(chỉ duyệt đúng tối đa size phần tử)* |
| **Bộ nhớ phụ (Auxiliary Space)** | O(n) *(tạo bản sao list n phần tử)* | O(size) *(chỉ tạo list kết quả tối đa size phần tử)* |
