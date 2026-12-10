# Phân tích và thiết kế: soạn tin Zalo

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
| --- | --- | --- | --- |
| 1. Xem tin nhắn | Chọn `1` (`str`) | `Tin nhắn: <nội dung>` (hoặc `Tin nhắn: (trống)` nếu không có từ nào) | Tin nhắn rỗng (Bẫy 3): `Tin nhắn: (trống)` |
| 2. Gõ một từ | Chọn `2` (`str`), sau đó nhập từ (`str`) | `Đã gõ "<từ>". Tin nhắn: <nội dung>` | Từ trống, có khoảng trắng, dài > 20 ký tự (Bẫy 5): `Lỗi: Mỗi lần gõ một từ, 1 đến 20 ký tự` |
| 3. Xóa từ cuối | Chọn `3` (`str`) | `Đã xóa "<từ>". Tin nhắn: <nội dung>` (hoặc `(trống)`) | Tin nhắn đang trống (Bẫy 5): `Lỗi: Tin nhắn đang trống` |
| 4. Hoàn tác | Chọn `4` (`str`) | `Đã hoàn tác (<gõ/xóa> "<từ>"). Tin nhắn: <nội dung>` (hoặc `(trống)`) | Hết lịch sử hoàn tác (Bẫy 3): `Lỗi: Không có thao tác để hoàn tác`; hoàn tác xóa (Bẫy 1) thêm lại từ vào cuối |
| 5. Làm lại | Chọn `5` (`str`) | `Đã làm lại (<gõ/xóa> "<từ>"). Tin nhắn: <nội dung>` (hoặc `(trống)`) | Không có thao tác chờ làm lại hoặc sau thao tác mới (Bẫy 2): `Lỗi: Không có thao tác để làm lại` |
| 6. Thoát | Chọn `6` (`str`) | `Đã lưu bản nháp. Tạm biệt!` và thoát vòng lặp | Nhập sai menu (Bẫy 5): `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 6.` và tiếp tục in lại menu |

## 2. Luồng chương trình

```text
1. Khởi tạo bản nháp rỗng, lần lượt gõ "Chào", "anh", "Hùng" (mỗi từ đẩy ("gõ", từ) vào undo_stack).
2. In menu chính (1..6).
3. Lặp cho đến khi chọn "6":
   - Đọc lựa chọn từ người dùng.
   - Nếu "1": in "Tin nhắn: " + draft.text().
   - Nếu "2": đọc từ; gọi type_word(draft, từ); nếu hợp lệ thì in kết quả, nếu sai thì in "Lỗi: <thông báo>".
   - Nếu "3": gọi delete_word(draft); nếu hợp lệ thì in kết quả, nếu rỗng thì in "Lỗi: <thông báo>".
   - Nếu "4": gọi undo(draft); nếu hợp lệ thì in kết quả, nếu rỗng thì in "Lỗi: <thông báo>".
   - Nếu "5": gọi redo(draft); nếu hợp lệ thì in kết quả, nếu rỗng thì in "Lỗi: <thông báo>".
   - Nếu "6": in "Đã lưu bản nháp. Tạm biệt
## 3. Hai ngăn xếp sau từng thao tác

| Thao tác | Tin nhắn | Ngăn xếp hoàn tác (đáy -> đỉnh) | Ngăn xếp làm lại (đáy -> đỉnh) |
| --- | --- | --- | --- |
| Khởi tạo (`Chào`, `anh`, `Hùng`) | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| 1. Xem tin nhắn | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh"), ("gõ", "Hùng")]` | `[]` |
| 3. Xóa từ cuối (`"Hùng"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("xóa", "Hùng")]` | `[]` |
| 2. Gõ `"Lan"` | `Chào anh Lan` | `[("gõ", "Chào"), ("gõ", "anh"), ("xóa", "Hùng"), ("gõ", "Lan")]` | `[]` |
| 4. Hoàn tác (bỏ `"Lan"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| 4. Hoàn tác (thêm lại `"Hùng"`) | `Chào anh Hùng` | `[("gõ", "Chào"), ("gõ", "anh")]` | `[("gõ", "Lan"), ("xóa", "Hùng")]` |
| 5. Làm lại (xóa `"Hùng"`) | `Chào anh` | `[("gõ", "Chào"), ("gõ", "anh"), ("xóa", "Hùng")]` | `[("gõ", "Lan")]` |
| 2. Gõ `"ơi"` (thao tác mới) | `Chào anh ơi` | `[("gõ", "Chào"), ("gõ", "anh"), ("xóa", "Hùng"), ("gõ", "ơi")]` | `[]` |

## 4. Đỉnh ở cuối hay ở đầu list

Nên đặt đỉnh ngăn xếp ở **cuối `list`** (`append` để đẩy, `pop()` không tham số để lấy):
* `push` và `pop` ở cuối `list`: độ phức tạp trung bình $O(1)$ vì không phải dịch chuyển các phần tử khác (chỉ tốn $O(n)$ trong trường hợp hiếm khi `list` tự mở rộng cấp phát vùng nhớ mới).
* `push` và `pop` ở đầu `list` (`insert(0, x)` / `pop(0)`): mỗi thao tác phải dịch chuyển toàn bộ các phần tử còn lại sang phải hoặc sang trái nên tốn $O(n)$.