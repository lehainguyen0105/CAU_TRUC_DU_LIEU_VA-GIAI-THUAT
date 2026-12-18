# Phân tích lỗi: dải Giá tốt

## 1. Chạy tay k = 3

Danh sách đầu vào: `[259, 99, 149, 389, 129, 99, 459, 75, 199]` (`n = 9`). Vòng lặp `i` chạy `0, 1, 2`:

| Lượt | min_index | List sau lượt |
|---|---|---|
| `i = 0` | `7` (giá `75`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 1` | `1` (giá `99`) | `[75, 99, 149, 389, 129, 99, 459, 259, 199]` |
| `i = 2` | `5` (giá `99`) | `[75, 99, 99, 389, 129, 149, 459, 259, 199]` |

- Vì sao `[75, 99, 99]` đúng nhưng trang shop vẫn lỗi: Sau 3 lượt Selection sort, 3 giá nhỏ nhất đã nằm ở 3 vị trí đầu nên lát cắt `[:3]` cho `[75, 99, 99]`, nhưng hoán đổi trực tiếp trên `prices` làm xáo trộn thứ tự đăng bán gốc của trang shop.

## 2. Lỗi đổi list gốc

- Dòng làm đổi list gốc: `prices[i], prices[min_index] = prices[min_index], prices[i]`.
- Cách sửa: Tạo bản sao `arr = prices[:]` (hoặc `list(prices)`), chạy hoán đổi trên `arr` và trả về `arr[:steps]`, giữ nguyên `prices`.

## 3. Lỗi với k âm

- Với `k = -2`, `range(-2)` chạy `0` lượt, còn `prices[:-2]` bỏ 2 phần tử cuối `[75, 99, 99, 389, 129, 149, 459]` thay vì trả về `[]`.
- Với `k = 0`, `range(0)` chạy `0` lượt và `prices[:0]` trả về `[]`. Trả về `[]` ngay khi `k <= 0` giúp xử lý chuẩn cả `k = 0` và `k < 0`.

## 4. Lỗi khi k lớn hơn số món

- Với list 4 món và `k = 10`, lỗi xảy ra ở lượt `i = 4` (lượt thứ 5), tại dòng `prices[i], prices[min_index] = prices[min_index], prices[i]` gây `IndexError: list index out of range` vì `range(k)` không giới hạn bởi `len(prices)`.

## 5. Số phép so sánh của k lượt

- Công thức (`k <= n`): `(n - 1) + (n - 2) + ... + (n - k) = k * (2n - k - 1) / 2`.
- Với `n = 2.000`, `k = 5`: `1999 + 1998 + 1997 + 1996 + 1995 = 9.985` phép so sánh (so với `1.999.000` nếu xếp cả list bằng Selection sort, chỉ bằng khoảng `0,5%`).

## 6. Khi nào chạy k lượt

- Nên chạy `k` lượt khi chỉ cần `k` phần tử đầu/cuối và `k` nhỏ hơn nhiều so với `n` (`k = 3..6` trên danh sách lớn).
- Tốn như nhau khi `k = n` hoặc `k = n - 1` (gần như xếp toàn bộ danh sách).

## 7. Bộ nhớ phụ

- Bộ nhớ phụ của bản sao `arr = prices[:]` là `O(n)`.
- Ý tưởng giữ list gốc không chép cả list: lưu danh sách chỉ số hoặc mảng trạng thái/đánh dấu phần tử đã chọn qua từng lượt để tìm giá nhỏ nhất tiếp theo.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| List rỗng: `prices = []`, `k = 3` | `[]` | `[]` |
| `k = 0`: `prices = [50, 20, 80]`, `k = 0` | `[]` | `[]` |
| `k` âm: `prices = [50, 20, 80]`, `k = -2` | `[]` | `[]` |
| `k` lớn hơn số món: `prices = [120, 80, 95, 60]`, `k = 10` | `[60, 80, 95, 120]` | `[60, 80, 95, 120]` |
| Giá trùng nhau: `prices = [99, 259, 99, 75]`, `k = 3` | `[75, 99, 99]` | `[75, 99, 99]` |