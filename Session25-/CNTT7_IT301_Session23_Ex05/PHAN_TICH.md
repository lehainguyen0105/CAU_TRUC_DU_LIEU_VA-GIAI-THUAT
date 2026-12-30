# Phân tích lỗi: sinh dữ liệu cho kiểm thử đối chiếu

## 1. Khoảng có low lớn hơn high
- Dòng gây lỗi: `high = rng.randint(0, 9)` (không ràng buộc cận dưới là `low`).
- Với bộ `([3, 5], 7, 2)`: `count_brute` trả `0` (vì không có giá nào thỏa `7 <= price <= 2`), còn `count_fast` trả `bisect_left([3, 5], 2) - bisect_left([3, 5], 7) = 0 - 2 = -2` (số đếm âm, vô nghĩa).
- Bộ không hợp lệ vi phạm tiền điều kiện (`low <= high` hoặc danh sách đã xếp), nên sự khác biệt giữa hai hàm có thể chỉ là hành vi undefined/sai lệch do dữ liệu rác chứ không chứng minh được lỗi nghiệp vụ.

## 2. Danh sách giá chưa xếp, giá trị quá rộng
- Dòng gây lỗi: `prices = [rng.randint(0, 1000000) for _ in range(size)]` (phạm vi quá rộng và không `sorted(...)`).
- `count_fast` dùng `bisect_left`, yêu cầu mảng đã xếp tăng dần để chia đôi đúng; nếu chưa xếp, kết quả tìm kiếm nhị phân không còn tương đương phép đếm khoảng.

## 3. Dữ liệu nào làm lộ lỗi thật của count_fast
- `count_fast` dùng `bisect_left(prices, high)` thay vì `bisect_right(prices, high)`, nên lỗi chỉ lộ khi có ít nhất một phần tử trong `prices` bằng đúng `high` (và nằm trong vùng ảnh hưởng của khoảng đếm).

| Khoảng giá trị | Khả năng một bộ có giá đúng bằng high |
|---|---|
| 0 đến 9 | Rất cao (thực tế hạt giống 1, 200 bộ: 63/200 ≈ 31.5%) |
| 0 đến 1.000.000 | Gần như không đáng kể (xác suất mỗi giá trúng `high` cỡ $10^{-6}$) |

## 4. Hai chỗ làm mất tác dụng của hạt giống
- Chỗ 1: trong `random_case`, gọi `random.randint(0, 8)` (bộ sinh toàn cục của module) thay vì `rng.randint(0, 8)`.
- Chỗ 2: trong `make_cases`, tạo `rng = random.Random()` không truyền `seed`.
- Chỉ sửa một chỗ chưa đủ: nếu chỉ sửa `make_cases`, `size` vẫn rút từ trạng thái toàn cục (bị ảnh hưởng bởi mã ngoài); nếu chỉ sửa `random_case`, `make_cases` vẫn khởi tạo seed ngẫu nhiên mỗi lần chạy.

## 5. Ba bộ đầu của hạt giống 1

| Bộ | count_brute | count_fast | Khác nhau? |
|---|---|---|---|
| `([1, 9], 4, 4)` | 0 | 0 | Không |
| `([0, 1, 3, 6, 7, 7, 7], 6, 9)` | 4 | 4 | Không |
| `([], 7, 8)` | 0 | 0 | Không |

## 6. Thứ tự sinh số
- Có ảnh hưởng trực tiếp vì `rng` là bộ sinh giả ngẫu nhiên tuần tự: đổi thứ tự gọi `randint` sẽ đổi toàn bộ chuỗi giá trị sinh ra (mất khớp với kịch bản hạt giống của đề).
- Nếu sinh `low` trước `size`, số lần gọi `rng` bị xáo trộn nên không còn ra đúng `([1, 9], 4, 4)`, `([0, 1, 3, 6, 7, 7, 7], 6, 9)`, `([], 7, 8)`.

## 7. Các kiểm tra cho phần sinh dữ liệu

| Kiểm tra | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Mọi bộ hợp lệ | `0 <= len(prices) <= 8`, giá `0..9` đã xếp, `0 <= low <= high <= 9` | Đạt (500/500 bộ hợp lệ qua `pytest`) |
| Cùng hạt giống cùng dữ liệu | `make_cases(7, 50) == make_cases(7, 50)` | Đạt (`True`) |
| Khác hạt giống khác dữ liệu | `make_cases(7, 50) != make_cases(8, 50)` | Đạt (`True`) |
| `count = 0` | `make_cases(1, 0) == []` | Đạt (`[]`) |