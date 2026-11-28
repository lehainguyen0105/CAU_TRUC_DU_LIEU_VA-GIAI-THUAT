# Phân tích và thiết kế: khung giờ cao điểm

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `parse_hour(text)` | `str` (chuỗi thời điểm) | `int` từ `0` đến `23` (VD: `"20:15"` -> `20`) | Bẫy 1 (`" 09:05 "`): trả về `9`. Bẫy 2 (`"24:10"`, `"07:60"`, `"9:05"`, `"ab:cd"`, `""`): trả về `None` |
| `count_by_hour(times)` | `list[str]` (danh sách các chuỗi giờ) | `tuple(list[int], int)` gồm mảng đúng 24 số nguyên đếm đơn theo giờ và số dòng lỗi | Bẫy 1 & 2: đơn thừa khoảng trắng vẫn cộng vào ô giờ; dòng sai định dạng cộng vào số dòng lỗi. Bẫy 5 (rỗng/toàn lỗi): mảng 24 số `0` và tổng số dòng lỗi |
| `peak_hour_message(times)` | `list[str]` (danh sách các chuỗi giờ) | `str`: `"Giờ cao điểm: HH:00 - HH:59 (X đơn). Bỏ qua Y dòng lỗi."` | Bẫy 3 (bằng nhau): chọn giờ sớm hơn. Bẫy 4 (giờ < 10): định dạng 2 chữ số (`"00:00"`, `"08:00"`). Bẫy 5 (không có đơn hợp lệ): `"Chưa có đơn hàng hợp lệ. Bỏ qua Y dòng lỗi."` |

## 2. Vì sao 24 ô đếm là đủ; các ô khác 0 sau kịch bản chạy thử
- Một ngày chỉ có cố định 24 khung giờ tròn (từ `0` đến `23`) và bài toán chỉ cần tổng số lượng đơn theo từng khung giờ chứ không cần lưu chi tiết từng đơn lẻ. Dùng mảng cố định 24 phần tử giúp đếm trực tiếp theo chỉ số giờ với bộ nhớ phụ O(1), không phụ thuộc vào số lượng đơn hàng lớn.
- Các ô khác 0 sau khi chạy danh sách mẫu `["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "20:59", "9:05", "13:01", "21:40"]` (và `invalid = 3` dòng lỗi):

| Giờ | Số đơn |
|---|---|
| 9 | 1 |
| 13 | 2 |
| 20 | 3 |
| 21 | 2 |

## 3. Các bước kiểm tra trong parse_hour
1. Kiểm tra `text` có phải kiểu `str` không; dùng `.strip()` để xóa khoảng trắng hai đầu.
2. Kiểm tra độ dài chuỗi sau khi cắt khoảng trắng phải đúng bằng `5` (`len(cleaned) == 5`).
3. Kiểm tra ký tự ở giữa phải là dấu hai chấm (`cleaned[2] == ":"`).
4. Kiểm tra 2 ký tự đầu (`cleaned[:2]`) và 2 ký tự cuối (`cleaned[3:]`) đều là chữ số (`isdigit()`).
5. Chuyển đổi sang số nguyên `hour = int(cleaned[:2])` và `minute = int(cleaned[3:])`.
6. Kiểm tra khoảng giá trị hợp lệ: `0 <= hour <= 23` và `0 <= minute <= 59`. Đúng thì trả về `hour`, sai trả về `None`.

- **Vì sao phải kiểm tra độ dài và dấu `:` trước khi gọi `int()`:** Nếu gọi `int()` ngay trên chuỗi sai định dạng (như `"ab:cd"`, `""`, `"9:05"`), chương trình sẽ ném ngoại lệ `ValueError` hoặc `IndexError` gây dừng đột ngột (vi phạm Bẫy 2) và tốn chi phí xử lý ngoại lệ khi chạy dữ liệu lớn.

## 4. Mã giả của peak_hour_message
```text
HÀM peak_hour_message(times):
    counts, invalid_count = count_by_hour(times)
    best_hour = 0
    max_orders = counts[0]

    DUYỆT h từ 1 đến 23:
        NẾU counts[h] > max_orders:   # Dùng '>' nghiêm ngặt để ưu tiên giờ sớm hơn
            max_orders = counts[h]
            best_hour = h

    NẾU max_orders == 0:
        TRẢ VỀ "Chưa có đơn hàng hợp lệ. Bỏ qua " + invalid_count + " dòng lỗi."

    hour_str = định dạng best_hour đủ 2 chữ số (thêm 0 ở đầu nếu < 10)
    TRẢ VỀ "Giờ cao điểm: " + hour_str + ":00 - " + hour_str + ":59 (" + max_orders + " đơn). Bỏ qua " + invalid_count + " dòng lỗi."