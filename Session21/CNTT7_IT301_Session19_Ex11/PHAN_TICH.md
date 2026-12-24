# Phân tích và thiết kế: cước theo vùng và khối lượng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `table_error` | `limits` (`list[int]`), `fees` (`list[int]`) | `None` | `"số mức cước phải nhiều hơn số ngưỡng một"` hoặc `"ngưỡng phải dương và tăng dần"` |
| `quote` | `zone` (`str`), `weight` (`int`), `tables` (`dict`) | `int` (cước đồng) | `"Vùng không hợp lệ: <zone>"`, `"Khối lượng không hợp lệ: <weight>"`, `"Bảng cước lỗi (<zone>): <lý do>"` |
| `quote_many` | `orders` (`list[tuple[str, str, int]]`), `tables` (`dict`) | `list[str]` gồm từng dòng và `"Tổng cước: <tổng>"` | Đơn lỗi thành `"<mã> | lỗi: <thông báo>"`, không cộng vào tổng; rỗng trả `["Tổng cước: 0"]` |

## 2. Chọn bisect_left hay bisect_right

Chọn **`bisect_left`** vì quy tắc "đến X g" gồm cả ngưỡng: `weight == X` phải giữ chỉ số cũ (cùng bậc), chỉ `weight > X` mới sang bậc kế tiếp.

| Gam (liên tỉnh) | bisect_left | bisect_right | Cước đúng |
|---|---:|---:|---:|
| 500 | 0 | 1 | 32000 |
| 501 | 1 | 1 | 37000 |
| 3000 | 3 | 4 | 52000 |
| 3001 | 4 | 4 | 68000 |

## 3. Bảng lỗi [500, 500, 2000]

- Với `weight = 500`: `bisect_left([500, 500, 2000], 500)` trả `0` (còn trong phạm vi `fees`).
- Với `weight = 700`: `bisect_left([500, 500, 2000], 700)` trả `2` (bỏ qua đoạn `[500, 500]` vì `500 < 700`, nhảy thẳng tới ngưỡng `2000`).
- Lý do vẫn ra số nhưng sai ý nghĩa: `bisect` giả định danh sách tăng ngặt để ánh xạ các khoảng nửa mở; ngưỡng trùng làm suy biến ranh giới khoảng nên mất tính đơn ánh với bậc cước.

## 4. Thiết kế quote và lưu đồ

- **B1:** Chuẩn hóa `zone = normalize(zone)`; nếu không có trong `tables` -> trả `"Vùng không hợp lệ: <zone>"`.
- **B2:** Kiểm tra `weight` là số nguyên/dương (`> 0`, không phải `bool`); nếu sai -> trả `"Khối lượng không hợp lệ: <weight>"`.
- **B3:** Lấy `limits, fees = tables[zone]`; kiểm tra hợp lệ bảng (có cache theo `(id(limits), id(fees))`); nếu lỗi -> trả `"Bảng cước lỗi (<zone>): <lý do>"`.
- **B4:** Tra `idx = bisect_left(limits, weight)` và trả `fees[idx]`.

```text
[Bắt đầu] -> B1: zone in tables? --(Sai)--> "Vùng không hợp lệ"
                   | (Đúng)
                   v
             B2: weight > 0? --(Sai)--> "Khối lượng không hợp lệ"
                   | (Đúng)
                   v
             B3: bảng hợp lệ? --(Sai)--> "Bảng cước lỗi"
                   | (Đúng)
                   v
             B4: idx = bisect_left(limits, weight) -> trả fees[idx]