# Phân tích và thiết kế: báo cáo doanh thu theo tuần và so với kỳ trước

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `period_total` | `prefix` (`list[int]`), `first_day` (`int`), `last_day` (`int`) | `int` tổng đoạn `[first_day, last_day]` | Raise `ValueError("khoảng ngày không hợp lệ")` nếu sai biên hoặc sổ rỗng |
| `week_totals` | `prefix` (`list[int]`) | `list[int]` tổng từng tuần 7 ngày | `[]` nếu sổ rỗng; tuần cuối ít hơn 7 ngày vẫn tính phần còn lại |
| `growth` | `prefix` (`list[int]`), `first_day` (`int`), `last_day` (`int`) | `(tổng, tổng_trước, chênh)` (`tuple[int, int, int]`) | `(tổng, None, None)` nếu kỳ trước chạm đầu sổ; raise `ValueError` nếu khoảng sai |
| `period_line` | `prefix` (`list[int]`), `first_day` (`int`), `last_day` (`int`) | `str` dạng `Ngày a đến b: X triệu, kỳ trước Y, chênh +d` | `... chưa đủ dữ liệu kỳ trước` hoặc `... khoảng ngày không hợp lệ` |
| `report` | `revenue` (`list[int]`), `periods` (`list[tuple[int, int]]`) | `list[str]` (dòng tuần + từng dòng kỳ) | Dòng đầu `Chưa có doanh thu` nếu sổ rỗng; lỗi 1 kỳ không làm hỏng kỳ khác |

## 2. Đổi ngày trên lịch sang phép trừ trên prefix

| Cần tính | Đoạn revenue[lo:hi] | Phép trừ | Điều kiện |
|---|---|---|---|
| kỳ first_day đến last_day | `revenue[first_day - 1 : last_day]` | `prefix[last_day] - prefix[first_day - 1]` | `1 <= first_day <= last_day <= n` |
| tuần thứ w | `revenue[7*(w-1) : min(7*w, n)]` | `prefix[min(7*w, n)] - prefix[7*(w-1)]` | `n > 0`, tuần cuối cắt theo `n` |
| kỳ liền trước | `revenue[first_day - span - 1 : first_day - 1]` | `prefix[first_day - 1] - prefix[first_day - span - 1]` | `span = last_day - first_day + 1`; `first_day - span >= 1` |

## 3. Mảng cộng dồn của 16 ngày và ba kỳ chạy tay
- `REVENUE = [42, 38, 51, 60, 75, 80, 47, 39, 55, 63, 70, 88, 91, 52, 44, 58]`
- `prefix = [0, 42, 80, 131, 191, 266, 346, 393, 432, 487, 550, 620, 708, 799, 851, 895, 953]`
- **8–14:** `prefix[14] - prefix[7] = 851 - 393 = 458` (trước `1..7`: `393`, chênh `+65`).
- **15–16:** `prefix[16] - prefix[14] = 953 - 851 = 102` (trước `13..14`: `799 - 656`? Đúng là `851 - 708 = 143`, chênh `-41`).
- **3–5:** `prefix[5] - prefix[2] = 266 - 80 = 186` (kỳ trước `0..2` thiếu dữ liệu).

## 4. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `REVENUE`, `(2, 2)` | `Ngày 2 đến 2: 38 triệu, kỳ trước 42, chênh -4` | Khớp |
| `REVENUE`, `(5, 3)` | `Ngày 5 đến 3: khoảng ngày không hợp lệ` | Khớp |
| `REVENUE`, `(0, 4)` | `Ngày 0 đến 4: khoảng ngày không hợp lệ` | Khớp |
| `[]`, `[(1, 1)]` | `['Chưa có doanh thu', 'Ngày 1 đến 1: khoảng ngày không hợp lệ']` | Khớp |
| `REVENUE`, `(9, 16)` | `Ngày 9 đến 16: 521 triệu, kỳ trước 432, chênh +89` | Khớp |
| `100000` ngày, `100000` kỳ | 100001 dòng, `< 2s` | Khớp |

## 5. Độ phức tạp
- `report`: thời gian $O(n + q)$, bộ nhớ phụ $O(n)$ (dựng `prefix` 1 lần, mỗi kỳ $O(1)$).
- Cộng lại từ đầu: $O(n + q \cdot n)$ — chậm hơn nhiều khi $n, q = 100.000$.