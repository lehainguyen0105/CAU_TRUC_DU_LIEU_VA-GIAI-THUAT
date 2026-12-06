# Phân tích và thiết kế: dọn đơn Pharmacity

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Menu chính (chung)** | Chuỗi lựa chọn `choice` (`str`: `"1"`–`"5"`) | Chuyển sang thực thi chức năng tương ứng | Nhập ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **1. Xem danh sách đơn** | Không nhập thêm | In từng đơn: `<i>. <mã> \| <trạng thái> \| <tiền>` và cuối cùng `Tổng: <n> đơn` | Danh sách rỗng (`orders == []`): `Chưa có đơn nào.` |
| **2. Nhận đơn** | `code` (`str`: dạng `PC` + 4 chữ số)<br>`amount_text` (`str`: số nguyên dương) | `Đã nhận đơn <MÃ>.` (thêm `[<MÃ>, "MOI", <tiền>]` vào cuối list) | Mã đơn sai dạng: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`<br>Số tiền sai/không dương: `Lỗi: Số tiền phải là số nguyên dương` |
| **3. Hủy đơn** | `code` (`str`: dạng `PC` + 4 chữ số) | `Đã hủy <k> đơn.` (chuyển mọi đơn có mã đó đang `"MOI"` sang `"HUY"`) | Mã đơn sai dạng: `Lỗi: Mã đơn phải có dạng PC và 4 chữ số`<br>Không có đơn mã đó đang `"MOI"` (không tồn tại hoặc đã `"HUY"`): `Lỗi: Không có đơn <MÃ> đang chờ` |
| **4.1. Bỏ đơn hủy** | Menu phụ chọn `"1"` (`str`) | `Đã bỏ <k> đơn hủy. Còn <n> đơn.` (giữ nguyên thứ tự các đơn `"MOI"`) | Không có đơn hủy: `Đã bỏ 0 đơn hủy. Còn <n> đơn.`<br>List rỗng / toàn bộ hủy: `Đã bỏ <k> đơn hủy. Còn 0 đơn.` |
| **4.2. Gộp đơn trùng liền nhau** | Menu phụ chọn `"2"` (`str`) | `Đã gộp <k> đơn trùng. Còn <n> đơn.` (giữ đơn đầu mỗi nhóm liền nhau) | Trùng không liền nhau (`A, B, A`), list rỗng, hoặc 1 đơn: không gộp, `Đã gộp 0 đơn trùng. Còn <n> đơn.` |
| **4.3. Đảo thứ tự** | Menu phụ chọn `"3"` (`str`) | `Đã đảo thứ tự danh sách.` (đảo tại chỗ bằng 2 chỉ số từ 2 đầu) | List rỗng hoặc 1 đơn: giữ nguyên, vẫn in `Đã đảo thứ tự danh sách.` |
| **Menu phụ (lỗi nhập)** | Nhập ngoài `"1"`–`"3"` (`str`) | Không thực hiện thao tác dọn | `Thao tác không hợp lệ, vui lòng chọn 1, 2 hoặc 3.` |
| **5. Thoát** | Không nhập thêm | `Cảm ơn đã sử dụng hệ thống Pharmacity. Tạm biệt!` và kết thúc chương trình | Không có |

---

## 2. Luồng chương trình

1. **Khởi tạo dữ liệu:** Gọi `orders = make_orders()` để nạp 9 đơn mẫu ban đầu.
2. **Vòng lặp menu chính (`while True`):**
   * Gọi `show_menu()` để hiển thị 5 chức năng và đọc lựa chọn `choice` từ bàn phím.
   * **Nếu `choice == "1"`:** Gọi `show_orders(orders)` để in toàn bộ đơn hiện có (hoặc thông báo rỗng).
   * **Nếu `choice == "2"`:** Đọc `code` và `amount_text`. Gọi `add_order(orders, code, amount_text)` trong khối `try...except ValueError`. Hợp lệ thì in xác nhận nhận đơn; lỗi thì in `Lỗi: <thông báo>` và quay lại menu.
   * **Nếu `choice == "3"`:** Đọc `code`. Gọi `cancel_order(orders, code)` trong khối `try...except ValueError`. Hợp lệ thì in số đơn đã hủy; lỗi thì in `Lỗi: <thông báo>` và quay lại menu.
   * **Nếu `choice == "4"`:** Gọi `clean_menu(orders)` để hiển thị menu phụ (`1`, `2`, `3`), đọc `sub_choice`, thực thi hàm dọn tại chỗ tương ứng (`drop_cancelled`, `merge_duplicates`, hoặc `reverse_in_place`) và in thông báo kết quả (hoặc báo lỗi nếu chọn sai).
   * **Nếu `choice == "5"`:** In câu chào tạm biệt và `break` để thoát vòng lặp.
   * **Trường hợp còn lại:** In thông báo lựa chọn menu chính không hợp lệ và lặp lại.

---

## 3. Chạy tay compact

Xét 9 đơn mẫu ban đầu (viết tắt chỉ số để dễ theo dõi: `1001(MOI)`, `1002(HUY)`, `1003a(MOI)`, `1003b(MOI)`, `1004(HUY)`, `1005a(MOI)`, `1005b(MOI)`, `1005c(MOI)`, `1006(MOI)`):

| Chỉ số đọc (`read_idx`) | Chỉ số ghi (`write_idx`) | Danh sách mã sau bước | Số lần gán |
|---|---|---|---|
| Ban đầu | `0` | `[1001, 1002*, 1003a, 1003b, 1004*, 1005a, 1005b, 1005c, 1006]` | `0` |
| `0` (`1001` - MOI) | `0 -> 1` *(cùng vị trí, không đổi chỗ)* | `[1001, 1002*, 1003a, 1003b, 1004*, 1005a, 1005b, 1005c, 1006]` | `0` |
| `1` (`1002` - HUY) | `1` *(bỏ qua)* | `[1001, 1002*, 1003a, 1003b, 1004*, 1005a, 1005b, 1005c, 1006]` | `0` |
| `2` (`1003a` - MOI) | `1 -> 2` *(đổi chỗ chỉ số 1 và 2)* | `[1001, 1003a, 1002*, 1003b, 1004*, 1005a, 1005b, 1005c, 1006]` | `2` |
| `3` (`1003b` - MOI) | `2 -> 3` *(đổi chỗ chỉ số 2 và 3)* | `[1001, 1003a, 1003b, 1002*, 1004*, 1005a, 1005b, 1005c, 1006]` | `4` |
| `4` (`1004` - HUY) | `3` *(bỏ qua)* | `[1001, 1003a, 1003b, 1002*, 1004*, 1005a, 1005b, 1005c, 1006]` | `4` |
| `5` (`1005a` - MOI) | `3 -> 4` *(đổi chỗ chỉ số 3 và 5)* | `[1001, 1003a, 1003b, 1005a, 1004*, 1002*, 1005b, 1005c, 1006]` | `6` |
| `6` (`1005b` - MOI) | `4 -> 5` *(đổi chỗ chỉ số 4 và 6)* | `[1001, 1003a, 1003b, 1005a, 1005b, 1002*, 1004*, 1005c, 1006]` | `8` |
| `7` (`1005c` - MOI) | `5 -> 6` *(đổi chỗ chỉ số 5 và 7)* | `[1001, 1003a, 1003b, 1005a, 1005b, 1005c, 1004*, 1002*, 1006]` | `10` |
| `8` (`1006` - MOI) | `6 -> 7` *(đổi chỗ chỉ số 6 và 8)* | `[1001, 1003a, 1003b, 1005a, 1005b, 1005c, 1006, 1002*, 1004*]` | `12` |

*(Ghi chú: Ký hiệu `*` đánh dấu đơn có trạng thái `"HUY"`. Hàm trả về `(7, 12)` — tức có `7` đơn `"MOI"` đứng đầu đúng thứ tự gốc và tổng `12` lần gán phần tử vào list).*

---

## 4. remove trong vòng lặp và dồn tại chỗ

| Cách | Số phần tử bị dịch | Big-O |
|---|---|---|
| `remove` trong vòng lặp | Mỗi lần `remove` phải dò tuyến tính từ đầu list để tìm phần tử (trung bình $n/2$ lần so sánh) rồi dồn toàn bộ các phần tử phía sau sang trái 1 ô (trung bình $n/2$ tham chiếu bị dịch). Với $k$ đơn hủy (ví dụ $k = 100.000$ trên $n = 200.000$), tổng số phần tử bị dò và dịch lên tới $\approx \frac{k \cdot n}{2} \approx 10^{10}$ thao tác. | $O(n^2)$ |
| Dồn tại chỗ (`compact` + `del`) | Duyệt đúng 1 lượt qua $n$ phần tử; mỗi đơn `"MOI"` dịch đúng 1 lần về vị trí `write_idx` (tối đa $n - k$ lần hoán đổi, tức tối đa $2(n - k)$ lần gán). Phần đuôi `orders[k:]` bị cắt bỏ trực tiếp mà không dồn phần tử nào. Với $n = 200.000$, tổng thao tác chỉ vài trăm nghìn phép tính (`< 0.05s`). | $O(n)$ |

* **Vì sao `del orders[k:]` ở cuối chỉ chạy một lần là chấp nhận được?**
  * Khi xóa một đoạn nằm ở **tận cùng bên phải** của `list` (từ chỉ số `k` đến `n - 1`), không có phần tử nào đứng phía sau đoạn bị xóa nên Python **không phải dịch chuyển bất kỳ tham chiếu nào** sang trái.
  * Python chỉ giảm bộ đếm tham chiếu của $n - k$ phần tử bị loại bỏ và cập nhật lại kích thước (`size`) của `list` thành `k` trong một lần duy nhất ($O(n - k) \le O(n)$), nên giữ nguyên độ phức tạp tuyến tính $O(n)$ cho toàn bộ hàm `drop_cancelled`.