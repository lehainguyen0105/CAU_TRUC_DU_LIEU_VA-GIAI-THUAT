# Phân tích và thiết kế: thứ tự lấy hàng

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `priority_rank` | `label: str` (hoặc kiểu bất kỳ khi lỗi/bẫy) | `int`: `0` (`"Hỏa tốc"`), `1` (`"Nhanh"`), `2` (`"Tiêu chuẩn"`), không phân biệt hoa thường và khoảng trắng đầu/cuối | `-1` khi rỗng, sai kiểu dữ liệu hoặc mức ưu tiên không nằm trong `LABELS` |
| `time_to_minutes` | `text: str` (hoặc kiểu bất kỳ khi lỗi/bẫy) | `int` từ `0` (`"00:00"`) đến `1439` (`"23:59"`), tính bằng `HH * 60 + MM` | `-1` khi sai định dạng (thiếu `:` hoặc không đủ 5 ký tự), chứa chữ cái, giờ ngoài `00..23` hoặc phút ngoài `00..59` |
| `dispatch_order` | `orders: list[tuple[str, str, str]]` | `list[str]` gồm các dòng `"<mã> | <hạng chuẩn> | <giờ>"` đã sắp xếp, theo sau là các dòng `"Bỏ qua <mã>: ..."` giữ nguyên thứ tự nhận | `["Không có đơn"]` khi `orders` rỗng; không làm biến đổi list `orders` ban đầu |

---

## 2. Dữ liệu dùng để so sánh hai đơn

Mỗi đơn hàng hợp lệ được quy đổi về khóa so sánh gồm 3 thành phần theo thứ tự ưu tiên giảm dần:

1. **`rank` (`int`):** Kết quả `priority_rank(label)` (`0` -> `1` -> `2`). Mức ưu tiên cao hơn (số nhỏ hơn) đứng trước.
2. **`minutes` (`int`):** Kết quả `time_to_minutes(text)` (`0` -> `1439`). Cùng mức ưu tiên thì đơn đặt sớm hơn (số phút nhỏ hơn) đứng trước.
3. **`code` (`str`):** Mã đơn hàng (ví dụ `"LZ0999"`, `"LZ1003"`, `"LZ1006"`). Cùng mức ưu tiên và cùng giờ đặt thì mã đơn nhỏ hơn theo thứ tự từ điển chuỗi đứng trước.

---

## 3. Chọn thuật toán

Chọn **Insertion Sort** (hoặc sắp xếp theo khóa `(rank, minutes, code)` bằng giải thuật chèn tối ưu trên dữ liệu gần xếp xong) cho danh sách đơn hợp lệ, vì dữ liệu kho thường đã gần theo thứ tự thời gian/mã và cần tận dụng khả năng dừng sớm khi gặp phần tử không lớn hơn khóa.

| Thuật toán | Số phép so sánh ước lượng (Bẫy 5) | Nhận xét |
|---|---|---|
| Selection | $\approx \frac{n(n-1)}{2}$ (với $n = 5003 \approx 1,25 \times 10^7$) | Không dừng sớm dù dữ liệu đã xếp sẵn hoặc gần xếp xong; tốn nhiều phép so sánh nhất |
| Bubble (có cờ) | Ít khi có cờ `swapped`, nhưng vẫn có thể lên tới hàng triệu nếu vài phần tử lệch phải đẩy ngược | Dừng sớm khi 1 lượt không đổi chỗ, nhưng khi có phần tử lệch phải (như 3 đơn `"Hỏa tốc"` cuối danh sách) vẫn phải hoán đổi nhiều lần |
| Insertion | Rất ít trên phần đã xếp sẵn, chỉ dịch thêm cho các phần tử lệch vị trí (vài nghìn đến vài chục nghìn tùy mức độ xáo trộn) | Tối ưu $O(n)$ khi gần xếp xong, dừng sớm ngay khi gặp phần tử nhỏ hơn hoặc bằng khóa; phù hợp nhất cho Bẫy 5 |

---

## 4. Giải thuật từng bước và lưu đồ

1. Nếu `orders` rỗng, trả về `["Không có đơn"]`.
2. Duyệt từng đơn `(code, raw_label, raw_time)` trong `orders` (không sửa `orders` gốc):
   - Tính `rank = priority_rank(raw_label)`. Nếu `rank == -1`, thêm `"Bỏ qua <code_đơn>: mức ưu tiên '<raw_label>' không hợp lệ"` vào `skipped` và chuyển đơn tiếp theo.
   - Tính `minutes = time_to_minutes(raw_time)`. Nếu `minutes == -1`, thêm `"Bỏ qua <code_đơn>: giờ '<raw_time>' không hợp lệ"` vào `skipped` và chuyển đơn tiếp theo.
   - Chuẩn hóa tên hạng `clean_label = LABELS[rank]`, tạo dòng hiển thị `f"{code} | {clean_label} | {raw_time}"`, lưu bản ghi `(rank, minutes, code, line)` vào `valid`.
3. Sắp xếp `valid` theo khóa `(rank, minutes, code)`.
4. Ghép danh sách dòng hợp lệ đã xếp với `skipped` và trả về kết quả.

---

## 5. Chạy tay kịch bản

Với danh sách mẫu gồm 8 đơn:
- `("LZ1001", "Tiêu chuẩn", "08:05")` -> hợp lệ: `(2, 485, "LZ1001", "LZ1001 | Tiêu chuẩn | 08:05")`
- `("LZ1002", "Nhanh", "08:20")` -> hợp lệ: `(1, 500, "LZ1002", "LZ1002 | Nhanh | 08:20")`
- `("LZ1003", " hỏa tốc ", "08:40")` -> hợp lệ: `(0, 520, "LZ1003", "LZ1003 | Hỏa tốc | 08:40")`
- `("LZ1004", "Nhanh", "07:55")` -> hợp lệ: `(1, 475, "LZ1004", "LZ1004 | Nhanh | 07:55")`
- `("LZ1005", "Siêu tốc", "08:00")` -> lỗi hạng -> vào `skipped`
- `("LZ1006", "Hỏa tốc", "08:40")` -> hợp lệ: `(0, 520, "LZ1006", "LZ1006 | Hỏa tốc | 08:40")`
- `("LZ1007", "Nhanh", "25:10")` -> lỗi giờ -> vào `skipped`
- `("LZ0999", "Hỏa tốc", "08:40")` -> hợp lệ: `(0, 520, "LZ0999", "LZ0999 | Hỏa tốc | 08:40")`

Sau khi xếp theo `(rank, minutes, code)`:
1. `LZ0999 | Hỏa tốc | 08:40` (`rank=0, min=520, code="LZ0999"`)
2. `LZ1003 | Hỏa tốc | 08:40` (`rank=0, min=520, code="LZ1003"`)
3. `LZ1006 | Hỏa tốc | 08:40` (`rank=0, min=520, code="LZ1006"`)
4. `LZ1004 | Nhanh | 07:55` (`rank=1, min=475, code="LZ1004"`)
5. `LZ1002 | Nhanh | 08:20` (`rank=1, min=500, code="LZ1002"`)
6. `LZ1001 | Tiêu chuẩn | 08:05` (`rank=2, min=485, code="LZ1001"`)
7. `Bỏ qua LZ1005: mức ưu tiên 'Siêu tốc' không hợp lệ`
8. `Bỏ qua LZ1007: giờ '25:10' không hợp lệ`

---

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[]` | `["Không có đơn"]` | `["Không có đơn"]` |
| `[("LZ1", "Tiêu chuẩn", "08:05"), ("LZ2", "Nhanh", "08:20"), ("LZ3", "Hỏa tốc", "09:00"), ("LZ4", "Nhanh", "07:55")]` | `["LZ3 \| Hỏa tốc \| 09:00", "LZ4 \| Nhanh \| 07:55", "LZ2 \| Nhanh \| 08:20", "LZ1 \| Tiêu chuẩn \| 08:05"]` | `["LZ3 \| Hỏa tốc \| 09:00", "LZ4 \| Nhanh \| 07:55", "LZ2 \| Nhanh \| 08:20", "LZ1 \| Tiêu chuẩn \| 08:05"]` |
| `[("LZ1006", "Hỏa tốc", "08:40"), ("LZ0999", "hỏa tốc", "08:40"), ("LZ1003", "Hỏa tốc", "08:40")]` | `["LZ0999 \| Hỏa tốc \| 08:40", "LZ1003 \| Hỏa tốc \| 08:40", "LZ1006 \| Hỏa tốc \| 08:40"]` | `["LZ0999 \| Hỏa tốc \| 08:40", "LZ1003 \| Hỏa tốc \| 08:40", "LZ1006 \| Hỏa tốc \| 08:40"]` |
| `[("LZ5", "Siêu tốc", "08:00"), ("LZ6", "Nhanh", "25:10"), ("LZ7", "Nhanh", "08:00")]` | `["LZ7 \| Nhanh \| 08:00", "Bỏ qua LZ5: mức ưu tiên 'Siêu tốc' không hợp lệ", "Bỏ qua LZ6: giờ '25:10' không hợp lệ"]` | `["LZ7 \| Nhanh \| 08:00", "Bỏ qua LZ5: mức ưu tiên 'Siêu tốc' không hợp lệ", "Bỏ qua LZ6: giờ '25:10' không hợp lệ"]` |
| `5003` đơn gần xếp xong (tải lớn) | Chạy dưới `1.0s`, 3 đơn `"Hỏa tốc"` cuối lên đầu, đủ `5003` dòng | Chạy hoàn tất dưới `1.0s`, đúng thứ tự đầu và đủ `5003` dòng |

---

## 7. Độ phức tạp

Gọi $n$ là tổng số đơn hàng trong `orders`:
- **Thời gian:** Quét kiểm tra và chuẩn hóa dữ liệu tốn $O(n)$. Bước sắp xếp danh sách đơn hợp lệ (tối đa $m \le n$ phần tử) tốn $O(n \log n)$ trong trường hợp tổng quát / xấu nhất, và tiến gần $O(n)$ khi dữ liệu đã gần xếp xong. Tổng thời gian: **$O(n \log n)$** (tốt nhất/gần xếp xong: **$O(n)$**).
- **Không gian (bộ nhớ phụ):** Lưu danh sách các bản ghi hợp lệ `valid` và danh sách lỗi `skipped` tốn **$O(n)$** bộ nhớ phụ.