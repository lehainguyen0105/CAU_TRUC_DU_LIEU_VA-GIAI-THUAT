# Phân tích và thiết kế: hàng chờ ưu tiên khách TikiNOW

## 1. Input / Output

| Hàm / phương thức | Đầu vào | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add` | `code` (mã khách, thường là `str`), `is_vip` (`bool`, mặc định `False`) | `True` (thêm thành công vào cuối hàng VIP hoặc hàng thường) | `False` nếu `code` đã có trong một trong hai hàng (kể cả khi đổi `is_vip` — Bẫy 4), giữ nguyên hàng; `True` nếu thêm lại sau khi đã phục vụ hết hoặc sau khi rỗng (Bẫy 5) |
| `serve` | Không có (chỉ thao tác trên `self`) | `str` (mã khách tiếp theo theo quy tắc ưu tiên và chống bỏ quên khách thường) | `None` khi cả hai hàng rỗng (Bẫy 5); chỉ phục vụ VIP liên tục khi chỉ có VIP (Bẫy 1); reset đếm lại sau 1 khách thường (Bẫy 2); ưu tiên khách thường đến sau khi đã có đủ 3 VIP (Bẫy 3) |
| `waiting` | Không có | `tuple[int, int]` dạng `(số_vip_đang_chờ, số_thường_đang_chờ)` | Vẫn trả `tuple[int, int]` chính xác hiện trạng của hai hàng trong mọi bẫy; `(0, 0)` khi rỗng |
| `serve_all` | `desk` (thể hiện của `PriorityDesk`) | `list[str]` gồm các mã khách theo đúng thứ tự được phục vụ tới khi hết cả hai hàng | `[]` nếu cả hai hàng rỗng; chạy hết toàn bộ khách theo thứ tự đúng trong Bẫy 1, 2, 3 và Bẫy 5 (8.000 khách < 1 giây) |

## 2. Thông tin lưu thêm; bảng điều kiện chọn hàng

Ngoài hai `deque` có sẵn (`self.vip` và `self.normal`), cần lưu thêm:
* `_vip_streak` (`int`, khởi tạo `0`): số khách VIP đã phục vụ liên tiếp kể từ lần gần nhất phục vụ một khách thường (hoặc từ đầu).
* `_waiting_codes` (`set`): tập hợp mã khách hiện đang nằm trong `self.vip` hoặc `self.normal` để kiểm tra trùng mã và xóa mã khi phục vụ trong $O(1)$.

| VIP đang chờ | Thường đang chờ | Số VIP liên tiếp | Phục vụ |
|---|---|---|---|
| Có (`len(vip) > 0`) | Không (`len(normal) == 0`) | Bất kỳ | Đầu hàng VIP (`vip.popleft()`), tăng `_vip_streak += 1` |
| Không (`len(vip) == 0`) | Có (`len(normal) > 0`) | Bất kỳ | Đầu hàng thường (`normal.popleft()`), đặt `_vip_streak = 0` |
| Có (`len(vip) > 0`) | Có (`len(normal) > 0`) | `< VIP_STREAK` (tức `< 3`) | Đầu hàng VIP (`vip.popleft()`), tăng `_vip_streak += 1` |
| Có (`len(vip) > 0`) | Có (`len(normal) > 0`) | `>= VIP_STREAK` (tức `>= 3`) | Đầu hàng thường (`normal.popleft()`), đặt `_vip_streak = 0` |
| Không (`len(vip) == 0`) | Không (`len(normal) == 0`) | Bất kỳ | Không phục vụ, trả `None` (giữ `_vip_streak`) |

## 3. Chạy tay ví dụ và bẫy 3

### Ví dụ chuẩn (`Thường: T1, T2`; `VIP: V1, V2, V3, V4, V5`; `VIP_STREAK = 3`)

| Lượt | Hàng VIP | Hàng thường | Số VIP liên tiếp | Phục vụ |
|---|---|---|---|---|
| 1 | `[V1, V2, V3, V4, V5]` | `[T1, T2]` | `0` | `V1` (sau lượt: streak = `1`) |
| 2 | `[V2, V3, V4, V5]` | `[T1, T2]` | `1` | `V2` (sau lượt: streak = `2`) |
| 3 | `[V3, V4, V5]` | `[T1, T2]` | `2` | `V3` (sau lượt: streak = `3`) |
| 4 | `[V4, V5]` | `[T1, T2]` | `3` | `T1` (sau lượt: streak = `0`) |
| 5 | `[V4, V5]` | `[T2]` | `0` | `V4` (sau lượt: streak = `1`) |
| 6 | `[V5]` | `[T2]` | `1` | `V5` (sau lượt: streak = `2`) |
| 7 | `[]` | `[T2]` | `2` | `T2` (sau lượt: streak = `0`) |

### Bẫy 3 (Đã phục vụ 3 VIP khi chưa có khách thường, sau đó `T1` vào)

| Lượt | Hàng VIP | Hàng thường | Số VIP liên tiếp | Phục vụ |
|---|---|---|---|---|
| 1 | `[V1, V2, V3, V4]` | `[]` | `0` | `V1` (sau lượt: streak = `1`) |
| 2 | `[V2, V3, V4]` | `[]` | `1` | `V2` (sau lượt: streak = `2`) |
| 3 | `[V3, V4]` | `[]` | `2` | `V3` (sau lượt: streak = `3`) |
| 4 (thêm `T1`) | `[V4]` | `[T1]` | `3` | `T1` (sau lượt: streak = `0`) |
| 5 | `[V4]` | `[]` | `0` | `V4` (sau lượt: streak = `1`) |

## 4. Vì sao dùng deque

* `collections.deque` hỗ trợ `append()` ở cuối và `popleft()` ở đầu đều trong thời gian $O(1)$.
* Nếu dùng `list` của Python và gọi `pop(0)`, mỗi lần lấy khách đầu hàng phải dịch chuyển các phần tử phía sau sang trái mất $O(n)$; phục vụ hết $n$ khách sẽ tốn $O(n^2)$, dễ chậm hoặc quá ngưỡng thời gian khi xử lý số lượng lớn khách (như 8.000 khách).

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| Bẫy 1 — Chỉ VIP (`V0..V4`), `serve_all` | `['V0', 'V1', 'V2', 'V3', 'V4']` | `['V0', 'V1', 'V2', 'V3', 'V4']` |
| Bẫy 1 — Chỉ thường (`T1, T2`), `serve_all` | `['T1', 'T2']` | `['T1', 'T2']` |
| Bẫy 2 — Đếm lại sau khách thường (`V1..V7`, `T1`, `T2`) | Sau `V1..V3`, phục vụ `T1` rồi reset streak về `0` nên phục vụ tiếp `V4, V5, V6` rồi `T2`, `V7` | `['V1', 'V2', 'V3', 'T1', 'V4', 'V5', 'V6', 'T2', 'V7']` |
| Bẫy 3 — `V1..V4` phục vụ 3 lần rồi `add("T1", False)`, `serve()` | Lượt 4 trả `'T1'` ngay | `'T1'` |
| Bẫy 4 — Trùng mã (`add("V1", True)` rồi `add("V1", False)` và `add("V1", True)`) | Đều trả `False`, `waiting()` giữ `(1, 0)` | `False`, `(1, 0)` |
| Bẫy 5 — Rỗng (`serve()`), thêm lại (`add("T9")`), và 8.000 khách (`serve_all`) | Rỗng trả `None`; thêm lại phục vụ `'T9'`; 8.000 khách xong `< 1s` | `None`, `'T9'`, 8.000 khách pass `< 1s` |

## 6. Độ phức tạp

Gọi $v$ là số khách VIP đang chờ và $t$ là số khách thường đang chờ:
* `add(code, is_vip)`: trung bình $O(1)$ (tra cứu/thêm trên `set` và `append` trên `deque` đều $O(1)$).
* `serve()`: $O(1)$ (`popleft` trên `deque`, `discard` trên `set` và cập nhật biến đếm đều $O(1)$).
* `waiting()`: $O(1)$ (`len` trên hai `deque` là $O(1)$).
* `serve_all(desk)`: $O(v + t)$ (lặp qua toàn bộ $v + t$ khách, mỗi lượt gọi `serve()` tốn $O(1)$).