# Phân tích lỗi: chèn đơn vào lịch lấy hàng

## 1. Chạy tay upper_position(times, "09:00"), mã hiện tại

Danh sách giờ ban đầu: `times = ["08:00", "08:30", "09:00", "09:00", "10:30"]`, khởi tạo `lo = 0`, `hi = 4`, `ket_qua = 5`.

| Vòng | lo | hi | mid | times[mid] | ket_qua | Quyết định |
|---|---|---|---|---|---|---|
| 1 | 0 | 4 | 2 | `"09:00"` | 2 | `"09:00" >= "09:00"` đúng -> `ket_qua = 2`, `hi = 1` |
| 2 | 0 | 1 | 0 | `"08:00"` | 2 | `"08:00" >= "09:00"` sai -> `lo = 1` |

- Dừng vì `lo == hi == 1`, trả về **`2`**.
- Kết quả đúng phải là **`4`** (chèn sau cụm `"09:00"` tại chỉ số 2, 3).

## 2. Lỗi làm đơn mới chen lên trước

- Dòng sai: `if times[mid] >= t:`.
- Hàm hiện tại đang tính vị trí chèn kiểu **`bisect_left`** (đứng trước các phần tử bằng `t`), thay vì **`bisect_right`** (đứng sau mọi phần tử bằng `t`).

## 3. Lỗi thứ hai (chỉ sửa dấu so sánh, đặt GH106)

- Chạy trên `times = ["08:00", "08:30", "09:00", "09:00", "10:30"]`, `t = "09:00"`, `ket_qua = 5`:
  - Vòng 1: `lo = 0, hi = 4, mid = 2`, `times[2] = "09:00"` (`> "09:00"` sai) -> `lo = 3`.
  - Vòng 2: `lo = 3, hi = 4, mid = 3`, `times[3] = "09:00"` (`> "09:00"` sai) -> `lo = 4`.
- Vòng lặp dừng khi `lo == hi == 4` (do điều kiện `while lo < hi:`).
- Phần tử chưa được xét: **`times[4]` (`"10:30"`)**.
- Hàm trả về **`5`** (ở ca này trùng khớp nhờ `ket_qua` khởi tạo bằng `len(times)`, nhưng với đoạn 1 phần tử cần kiểm tra `times[hi] > t` sẽ dễ sai biên).
- Lỗi thứ hai: **`while lo < hi:`** thiếu dấu `=` nên bỏ qua lần xét khi đoạn còn đúng 1 phần tử.

## 4. Vì sao đơn 07:30 vẫn đúng

- `"07:30"` nhỏ hơn mọi phần tử trong danh sách, nên ở mọi vòng `times[mid] >= "07:30"` đều đúng, kéo `hi` dồn về `0` và cập nhật `ket_qua = 0` trước khi vòng lặp kết thúc.

## 5. Chạy tay bản đã sửa (t = "10:30")

Lịch trước `GH109` có 8 đơn: `times = ["07:30", "08:00", "08:30", "09:00", "09:00", "09:00", "10:30", "11:00"]`, `ket_qua = 8`.

- Vòng 1: `lo = 0, hi = 7, mid = 3`, `times[3] = "09:00"` (`> "10:30"` sai) -> `lo = 4`.
- Vòng 2: `lo = 4, hi = 7, mid = 5`, `times[5] = "09:00"` (`> "10:30"` sai) -> `lo = 6`.
- Vòng 3: `lo = 6, hi = 7, mid = 6`, `times[6] = "10:30"` (`> "10:30"` sai) -> `lo = 7`.
- Vòng 4: `lo = 7, hi = 7, mid = 7`, `times[7] = "11:00"` (`> "10:30"` đúng) -> `ket_qua = 7`, `hi = 6`.
- Dừng vì `lo (7) > hi (6)`, trả về **`7`**.

## 6. Độ phức tạp của book

- Dựng list giờ `times = [s[0] for s in slots]`: $O(n)$.
- Tìm vị trí bằng `upper_position`: $O(\log n)$.
- Chèn `slots.insert(i, ...)`: $O(n)$.
- Tổng: $O(n)$ mỗi lần đặt.
- Cách giảm chi phí dựng list giờ: duy trì song song một danh sách `times` (hoặc bọc trong lớp quản lý lịch giữ `slots` và `times` đồng bộ) để không phải duyệt lại toàn bộ `slots` mỗi lần gọi `book`.

## 7. Nếu đổi quy định

- Đổi điều kiện trong `upper_position` từ `times[mid] > t` sang **`times[mid] >= t`** (tức dùng biên trái kiểu `bisect_left`).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Lịch rỗng `[]`, đặt `("09:00", "GH1")` | Vị trí `0`, lịch `[("09:00", "GH1")]` | Vị trí `0`, lịch `[("09:00", "GH1")]` |
| Giờ trùng: `GH106` lúc `"09:00"` trên lịch gốc | Vị trí `4` | Vị trí `4` |
| Sớm hơn mọi đơn: `GH107` lúc `"07:30"` | Vị trí `0` | Vị trí `0` |
| Muộn hơn mọi đơn: `GH108` lúc `"11:00"` | Vị trí `7` | Vị trí `7` |
| Trùng đơn cuối: `GH109` lúc `"10:30"` | Vị trí `7` | Vị trí `7` |