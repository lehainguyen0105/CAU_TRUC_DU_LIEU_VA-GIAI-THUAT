# Phân tích và thiết kế: dọn danh sách đơn tại chỗ

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `remove_cancelled` | `orders`: `list[tuple[str, str]]` | `int` (số đơn hủy đã xóa) và sửa `orders` tại chỗ giữ nguyên thứ tự các đơn còn lại. | - **Đơn hủy liền nhau:** Xóa đủ mọi đơn hủy, trả về đúng tổng số đã xóa.<br>- **Không có đơn hủy / list rỗng:** Giữ nguyên `orders`, trả về `0`.<br>- **Toàn bộ hủy:** `orders` thành `[]`, trả về `len(orders)` ban đầu.<br>- **Tham chiếu:** `orders` vẫn là cùng đối tượng ban đầu (`is` cho `True`). |
| `keep_last` | `orders`: `list[tuple[str, str]]`<br>`k`: `int` | `int` (số đơn cũ đã bỏ `n - k`) và sửa `orders` tại chỗ chỉ giữ `k` đơn cuối. | - **`k >= len(orders)`:** Giữ nguyên `orders`, trả về `0`.<br>- **`k <= 0`:** `orders` thành `[]`, trả về `len(orders)` ban đầu.<br>- **List rỗng:** `orders` giữ `[]`, trả về `0`. |
| `cleanup_message` | `orders`: `list[tuple[str, str]]`<br>`k`: `int` | `str`: `"Đã xóa <x> đơn hủy, bỏ <y> đơn cũ, còn <z> đơn."` sau khi sửa `orders` tại chỗ qua 2 bước. | - **200.000 đơn:** Xử lý xong trong `< 1` giây nhờ độ phức tạp $O(n)$, vẫn giữ nguyên đối tượng `orders` ban đầu. |

---

## 2. Bản cũ: vì sao bỏ sót, số tham chiếu phải dịch

* **Vì sao bỏ sót đơn hủy đứng liền nhau:**
  * Xét ví dụ 7 đơn: `[('GF1','DONE'), ('GF2','CANCELLED'), ('GF3',' cancelled '), ('GF4','DONE'), ('GF5','PENDING'), ('GF6','Cancelled'), ('GF7','DONE')]`.
  * Tại `i = 1`, bản cũ xóa `GF2` bằng `orders.remove(...)`. Toàn bộ phần sau dồn sang trái 1 ô khiến `GF3` trượt từ chỉ số `2` về chỉ số `1`.
  * Sang vòng lặp kế tiếp, biến chạy tăng lên `i = 2` (tức `GF4`), vô tình **nhảy qua chỉ số `1` và bỏ sót `GF3`**.
* **Số tham chiếu phải dịch và độ kém hiệu quả:**
  * Mỗi lần gọi `orders.remove(item)` phải quét tuyến tính từ đầu list ($i + 1$ lần so sánh) rồi dồn toàn bộ $n - i - 1$ phần tử phía sau sang trái 1 ô.
  * Trên ví dụ 7 đơn, chỉ 2 lần `remove` (`GF2` và `GF6`) đã tốn $2 + 5 = 7$ lần so sánh và $5 + 1 = 6$ lần dịch tham chiếu (mà vẫn sai kết quả).
  * Với 200.000 đơn có ~66.667 đơn hủy, tổng số phép so sánh và dịch tham chiếu xấp xỉ $\frac{66.667 \times 200.000}{2} \approx \mathbf{6,67 \times 10^9}$ thao tác ($O(n^2)$), vượt xa ngưỡng 1 giây.

---

## 3. Cách dọn một lượt; chạy tay ví dụ

* **Cách hoạt động:** Dùng 2 con trỏ: con trỏ đọc duyệt qua từng phần tử từ `0` đến `n - 1`, và con trỏ ghi `write_idx` (khởi đầu `0`) đánh dấu vị trí kế tiếp cho đơn hợp lệ. Nếu đơn không hủy, gán `orders[write_idx] = order` và tăng `write_idx += 1`; nếu đơn hủy thì bỏ qua. Cuối cùng dùng `del orders[write_idx:]` cắt bỏ phần thừa ở đuôi tại chỗ.
* **Lệnh gán mới `orders = [o for o in orders if ...]` có đạt yêu cầu không?** Không, vì tạo ra một đối tượng `list` mới và chỉ đổi biến cục bộ bên trong hàm (`orders is same` trả về `False`), làm màn hình và bộ đếm doanh thu bên ngoài vẫn giữ danh sách cũ chưa dọn.
* **Chi phí lệnh cắt đuôi `del orders[write_idx:]`:** Cắt ở cuối list không cần dịch chuyển phần tử nào phía sau, chỉ giảm kích thước `size` của list và giải phóng tham chiếu $n - \text{write\_idx}$ ô cuối (tối đa $O(n)$), không làm tăng Big-O tổng thể của hàm ($O(n) + O(n) = O(n)$).

**Chạy tay trên ví dụ 7 đơn (`GF1`..`GF7`):**

| Bước | Chỉ số đọc | Chỉ số ghi (`write_idx`) | List (`orders`) |
|---|---|---|---|
| Ban đầu | — | `0` | `[GF1, GF2(Hủy), GF3(Hủy), GF4, GF5, GF6(Hủy), GF7]` |
| 1 (`GF1`) | `0` | `0 -> 1` | `[GF1, GF2(Hủy), GF3(Hủy), GF4, GF5, GF6(Hủy), GF7]` |
| 2 (`GF2`) | `1` | `1` *(bỏ qua)* | `[GF1, GF2(Hủy), GF3(Hủy), GF4, GF5, GF6(Hủy), GF7]` |
| 3 (`GF3`) | `2` | `1` *(bỏ qua)* | `[GF1, GF2(Hủy), GF3(Hủy), GF4, GF5, GF6(Hủy), GF7]` |
| 4 (`GF4`) | `3` | `1 -> 2` | `[GF1, GF4, GF3(Hủy), GF4, GF5, GF6(Hủy), GF7]` |
| 5 (`GF5`) | `4` | `2 -> 3` | `[GF1, GF4, GF5, GF4, GF5, GF6(Hủy), GF7]` |
| 6 (`GF6`) | `5` | `3` *(bỏ qua)* | `[GF1, GF4, GF5, GF4, GF5, GF6(Hủy), GF7]` |
| 7 (`GF7`) | `6` | `3 -> 4` | `[GF1, GF4, GF5, GF7, GF5, GF6(Hủy), GF7]` |
| Cắt đuôi | — | `del orders[4:]` | `[GF1, GF4, GF5, GF7]` *(trả về `7 - 4 = 3`)* |

---

## 4. keep_last có ghi đè không

* **Không bao giờ ghi đè lên đơn chưa kịp dời.**
* **Lý do:** Hàm chỉ thực hiện vòng lặp dời khi $0 < k < n$, nên chỉ số bắt đầu đọc `start = n - k` luôn thỏa mãn `start > 0`. Tại mỗi bước `write_idx` chạy từ `0` đến `k - 1`, ô bị ghi đè nằm tại `write_idx`, còn ô được đọc nằm tại `start + write_idx`. Vì `write_idx < start + write_idx`, vị trí ghi luôn nằm bên trái vị trí đọc — tức là chỉ ghi đè lên các đơn cũ đầu danh sách cần loại bỏ hoặc các ô đã được sao chép lên trước đó.

---

## 5. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|
| `[('GF1','DONE'), ('GF2','CANCELLED'), ('GF3',' cancelled '), ('GF4','DONE')]` *(Bẫy 1: hủy liền nhau)* | `remove_cancelled` trả về `2`; list còn `[('GF1','DONE'), ('GF4','DONE')]` | Khớp (`2`, `[('GF1','DONE'), ('GF4','DONE')]`) |
| `[('GF1','DONE'), ('GF2','PENDING')]` *(Bẫy 2a: không có đơn hủy)* | `remove_cancelled` trả về `0`; list giữ nguyên 2 đơn | Khớp (`0`, giữ nguyên) |
| `[('GF1','CANCELLED'), ('GF2','Cancelled')]` *(Bẫy 2b: toàn bộ đều hủy)* | `remove_cancelled` trả về `2`; list thành `[]` | Khớp (`2`, `[]`) |
| List 4 đơn, gọi `keep_last(orders, 4)` và `keep_last(orders, 10)` *(Bẫy 3a: `k >= n`)* | Trả về `0`; list giữ nguyên 4 đơn | Khớp (`0`, giữ nguyên) |
| List 4 đơn, gọi `keep_last(orders, 0)` và `keep_last(orders, -2)` *(Bẫy 3b: `k <= 0`)* | Trả về `4`; list thành `[]` | Khớp (`4`, `[]`) |
| `same = big` (200.000 đơn), `cleanup_message(big, 1000)` *(Bẫy 4 & 5: tại chỗ & hiệu năng)* | `same is big` là `True`; chạy `< 1s`; chuỗi `"Đã xóa 66667 đơn hủy, bỏ 132333 đơn cũ, còn 1000 đơn."` | Khớp (`True`, chạy trong `~0.04s`, chuỗi khớp 100%) |

---

## 6. Độ phức tạp

| Cách | Thời gian | Bộ nhớ phụ |
|---|---|---|
| Bản cũ | $O(n^2)$ | $O(1)$ |
| `remove_cancelled` | $O(n)$ | $O(1)$ |
| `keep_last` | $O(n)$ *(gồm $O(k)$ bước dời và $O(n - k)$ bước cắt đuôi)* | $O(1)$ |