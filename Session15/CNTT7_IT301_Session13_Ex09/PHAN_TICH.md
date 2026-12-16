# Phân tích và thiết kế: sổ tài xế

## 1. Input / Output

Quy ước chuẩn hóa: gọi `normalize(code)` để bỏ khoảng trắng hai đầu và đổi sang chữ in hoa trước khi kiểm tra hoặc tra cứu. Mã hợp lệ sau chuẩn hóa bắt đầu bằng `"TX"` và theo sau là 4 hoặc 5 chữ số ASCII (`0-9`).

| Hàm / phương thức | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `is_valid_code` | `code: str` | `True` (nếu sau chuẩn hóa có dạng `"TX"` + 4 hoặc 5 chữ số); ngược lại `False` | Bẫy 1 (mã viết khác kiểu như `" tx1002 "`): `True`; Bẫy 3 (`""`, `"TX"`, `"TX123"`, `"TX123456"`, `"TX12a4"`, `"AB1234"`): `False` |
| `register` | `code: str`, `name: str` | `"Đã đăng ký <MÃ>: <name>"`, lưu tài xế mới với trạng thái `"Nghỉ"` | Bẫy 1 & 2 (mã trùng, kể cả khác kiểu): `"Mã đã tồn tại: <MÃ>"`, giữ nguyên tên cũ; Bẫy 3 (mã sai dạng): `"Mã không hợp lệ: <MÃ>"` |
| `set_status` | `code: str`, `status: str` | `"<MÃ>: <status>"` (khi `status` hợp lệ và mã có trong sổ) | Trạng thái sai: `"Trạng thái không hợp lệ: <status>"` (kiểm tra trước khi tra mã); mã không tồn tại: `"Không có tài xế <MÃ>"`; Bẫy 4: đặt `"Sẵn sàng"` 2 lần liên tiếp hoặc rời `"Sẵn sàng"` cập nhật bộ đếm đúng, lệnh bị từ chối không đổi bộ đếm |
| `lookup` | `code: str` | `"<MÃ> \| <name> \| <status>"` | Mã không có trong sổ: `"Không có tài xế <MÃ>"`; Bẫy 1: chuẩn hóa mã trước khi tra cứu |
| `count_available` | Không có tham số | `int`: số tài xế đang có trạng thái `"Sẵn sàng"` | Bẫy 4 & 5: trả về ngay `int` trong $O(1)$, không đổi khi lệnh lỗi hoặc bị từ chối |

## 2. Chạy tay set_status của kịch bản

Sau khi đăng ký `TX1001` (`"Nghỉ"`) và `TX1002` (`"Nghỉ"`), bộ đếm ban đầu là `0`.

| Lệnh | Trạng thái TX1001 | Trạng thái TX1002 | Bộ đếm |
|---|---|---|---|
| `set_status("TX1001", "Sẵn sàng")` | `Sẵn sàng` | `Nghỉ` | `1` |
| `set_status("tx1002", "Sẵn sàng")` | `Sẵn sàng` | `Sẵn sàng` | `2` |
| `set_status("TX1002", "Đang chở khách")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX1001", "Sẵn sàng")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX9999", "Nghỉ")` | `Sẵn sàng` | `Đang chở khách` | `1` |
| `set_status("TX1001", "Bay")` | `Sẵn sàng` | `Đang chở khách` | `1` |

## 3. Giá trị lưu trong HashTable

* Khóa lưu trong `HashTable` là mã tài xế đã chuẩn hóa (`str`, ví dụ `"TX1001"`).
* Giá trị lưu tương ứng là đối tượng mutable lưu `name` và `status` của tài xế.
* Khi gọi `set_status`, ta lấy bản ghi qua `self._table.get(norm)` và cập nhật trực tiếp thuộc tính trạng thái trên đối tượng đó tại chỗ, nên không cần gọi lại `put` (tránh duyệt tìm hoặc băm lại thêm lần nữa).
* Ví dụ một ô của `HashTable` sau khi đăng ký `TX1001` và `TX1002` (chaining bằng danh sách các cặp `[key, value]` trong mỗi ô):
  * Nếu `TX1001` rơi vào ô `i` và `TX1002` rơi vào ô `j`: ô `i` chứa `[["TX1001", DriverRecord("Nguyễn Văn An", "Nghỉ")]]`, ô `j` chứa `[["TX1002", DriverRecord("Trần Thị Bình", "Nghỉ")]]`.
  * Nếu hai mã trùng chỉ số ô `m`: ô `m` chứa nhiều cặp `[key, value]` nằm nối tiếp nhau trong cùng một `list` bucket.

## 4. Vì sao count_available là O(1)

* `count_available()` trả về trực tiếp biến đếm `self._available_count` đã được cập nhật mỗi khi chuyển vào hoặc rời khỏi trạng thái `"Sẵn sàng"` (không đổi khi đặt trùng trạng thái cũ hoặc khi lệnh bị từ chối).
* Nếu duyệt toàn bộ `HashTable`, mỗi lần gọi tốn $O(\text{capacity} + N)$. Với `100.000` tài xế và `100.000` lần gọi, số phép kiểm tra lên tới cỡ $10^{10}$ (hàng chục tỷ bước), gây chậm nghiêm trọng; giữ biến đếm giúp mỗi lần gọi chỉ tốn **$O(1)$**.

## 5. Kiểm tra mã đã tồn tại

* Trong `register(code, name)`, sau khi chuẩn hóa `norm = normalize(code)` và kiểm tra `is_valid_code(norm)`, ta gọi `self._table.get(norm)`.
* `HashTable` sử dụng hàm băm và tự nhân đôi số ô khi hệ số tải vượt `0.75`, nên tra cứu khóa `norm` tốn trung bình **$O(1)$**.
* Phải chuẩn hóa trước khi kiểm tra để `" tx1002 "`, `"Tx1002"`, và `"TX1002"` đều quy về `"TX1002"`, tránh đăng ký trùng và bảo đảm mọi thao tác đều trỏ đúng một bản ghi tài xế.

## 6. Bộ dữ liệu thử

| Đầu vào | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `register(" tx1002 ", "Bình")` rồi `lookup("Tx1002")` | `"Đã đăng ký TX1002: Bình"` và `"TX1002 \| Bình \| Nghỉ"` | `"Đã đăng ký TX1002: Bình"` và `"TX1002 \| Bình \| Nghỉ"` |
| `register("TX1001", "An")` rồi `register("tx1001", "Cường")` | Lần 1: `"Đã đăng ký TX1001: An"`; Lần 2: `"Mã đã tồn tại: TX1001"` (tên giữ nguyên `"An"`) | Lần 1: `"Đã đăng ký TX1001: An"`; Lần 2: `"Mã đã tồn tại: TX1001"` (tên giữ nguyên `"An"`) |
| `register("TX12a4", "X")` / `register("", "X")` / `register("AB1234", "X")` | `"Mã không hợp lệ: TX12A4"` / `"Mã không hợp lệ: "` / `"Mã không hợp lệ: AB1234"` | `"Mã không hợp lệ: TX12A4"` / `"Mã không hợp lệ: "` / `"Mã không hợp lệ: AB1234"` |
| `set_status("TX1001", "Sẵn sàng")` hai lần liên tiếp rồi `set_status("TX1001", "Nghỉ")` | Bộ đếm: `0` -> `1` -> `1` -> `0` | Bộ đếm: `0` -> `1` -> `1` -> `0` |
| `set_status("TX9999", "Bay")` (trạng thái sai và mã không có) | `"Trạng thái không hợp lệ: Bay"` (kiểm tra trạng thái trước) | `"Trạng thái không hợp lệ: Bay"` |
| `100.000` tài xế, đổi một nửa sang `"Sẵn sàng"`, gọi `count_available()` `100.000` lần | Xong dưới `3` giây, `count_available() == 50000`, tổng `100.000` lần gọi là `50000 * 100000` | Xong dưới `3` giây, khớp toàn bộ giá trị kiểm tra |

## 7. Độ phức tạp

Gọi $N$ là số tài xế hiện có trong sổ (`HashTable`); độ dài chuỗi mã tài xế cố định nhỏ (6–7 ký tự).

| Hàm | Thời gian | Bộ nhớ phụ |
|---|---|---|
| `is_valid_code` | $O(1)$ (chuẩn hóa và kiểm tra tiền tố + 4–5 chữ số độ dài cố định) | $O(1)$ |
| `register` | $O(1)$ trung bình (tra và chèn vào `HashTable` tự mở rộng; resize tốn $O(N)$ nhưng khấu hao trung bình $O(1)$) | $O(1)$ mỗi bản ghi thêm mới (toàn sổ $O(N)$) |
| `set_status` | $O(1)$ trung bình (kiểm tra trạng thái hợp lệ, tra bản ghi qua `HashTable.get`, cập nhật tại chỗ và biến đếm) | $O(1)$ |
| `lookup` | $O(1)$ trung bình (tra khóa qua `HashTable.get`) | $O(1)$ |
| `count_available` | $O(1)$ (đọc trực tiếp biến đếm đã duy trì) | $O(1)$ |