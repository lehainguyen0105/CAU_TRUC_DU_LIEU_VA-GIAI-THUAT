# Phân tích và thiết kế: lệnh chờ Agribank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem lệnh chờ** | Chọn `1` (`str`) | Từng dòng `<ma_lenh> \| <tai_khoan> \| <money(so_tien)>` và dòng `Tổng: <n> lệnh, <money(tong_tien)>` | Danh sách rỗng hiển thị `Tổng: 0 lệnh, 0đ`, không lỗi |
| **2. Nhập lệnh** | Tài khoản nhận (`str`, 13 chữ số) và số tiền (`str` chuyển sang `int`, từ `10.000` đến `500.000.000`) | `Đã nhập <ma_lenh>: <money(so_tien)>. Còn <size> lệnh chờ.` (mã `LCxxxx` tăng dần qua `line.issued`, không dùng lại) | TK sai/không đủ 13 chữ số: `Lỗi: Số tài khoản phải gồm 13 chữ số`; tiền sai/âm/thập phân/ngoài khoảng: `Lỗi: Số tiền phải là số nguyên từ 10.000 đến 500.000.000` |
| **3. Xử lý lệnh** | Số lệnh `k` (`str` chuyển sang `int` dương `>= 1`) | Từng dòng `Đã xử lý <ma_lenh>: <money(so_tien)>` theo FIFO và dòng `Còn <size> lệnh chờ.` (`k > size` thì xử lý hết) | Hàng đợi rỗng: `Lỗi: Không có lệnh chờ xử lý`; `k` không phải số nguyên dương: `Lỗi: Số lệnh phải là số nguyên dương` |
| **4. Đo so sánh với list** | Chọn `4` (`str`) | Bảng `n \| pop(0) (ms) \| remove_first (ms)` cho `10000`, `20000`, `40000` và dòng `Bộ nhớ mỗi phần tử: list <slot> byte, node <node> byte` | Dựng dữ liệu trước khi bấm giờ; không làm thay đổi hàng chờ đang vận hành |
| **5. Thoát** | Chọn `5` (`str`) | `Agribank cảm ơn quý khách!` và thoát vòng lặp menu | Lựa chọn menu khác `1..5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `make_line()` tạo `OrderLine` (`head = None`, `tail = None`, `size = 0`, `issued = 0`) và nạp sẵn 4 lệnh mẫu (`LC0001` đến `LC0004`).
2. **Vòng lặp menu chính:** In menu `1..5` bằng `show_menu()` và đọc lựa chọn; bắt `EOFError` để thoát gọn nếu hết luồng nhập, mọi lỗi dữ liệu in `Lỗi: <thông báo>` mà không làm dừng chương trình.
3. **Nhánh 1 — Xem lệnh chờ:** Duyệt từ `line.head` tới `None`, in từng lệnh và in dòng `Tổng: <line.size> lệnh, <money(pending_total(line))>`.
4. **Nhánh 2 — Nhập lệnh:** Đọc tài khoản và số tiền, gọi `submit(line, acc, amt)` kiểm tra định dạng/khoảng tiền, tăng `line.issued` sinh mã `LCxxxx`, gọi `add_last()` cập nhật `tail` (và `head` nếu rỗng) rồi tăng `size` trong $O(1)$.
5. **Nhánh 3 — Xử lý lệnh:** Nếu `line.size == 0` in `Lỗi: Không có lệnh chờ xử lý`; ngược lại đọc `k`, gọi `process(line, k_text)` lấy tối đa `min(k, line.size)` lệnh đầu bằng `remove_first()` trong $O(1)$ (khi lấy node cuối đưa `head = None`, `tail = None`, `size = 0`).
6. **Nhánh 4 — Đo so sánh với list:** Dựng sẵn `list` và `OrderLine` với `n` phần tử ngoài vùng đo thời gian, bấm giờ riêng thao tác xả hết từ đầu bằng `pop(0)` và `remove_first()`, rồi tính bộ nhớ qua `memory_per_item()`.
7. **Nhánh 5 — Thoát:** In `Agribank cảm ơn quý khách!` và kết thúc vòng lặp.

## 3. Thời gian

| Thao tác | list | Danh sách liên kết | Lý do |
|---|---|---|---|
| Lấy một phần tử ở đầu | $O(n)$ | $O(1)$ | `list.pop(0)` phải dịch `n - 1` phần tử phía sau sang trái; `remove_first()` chỉ dời `head = head.next` và giảm `size` (nếu rỗng thì `tail = None`), không duyệt danh sách |
| Lấy hết n phần tử | $O(n^2)$ | $O(n)$ | Gọi `pop(0)` `n` lần tốn $\sum_{i=1}^{n-1} i = \frac{n(n-1)}{2}$ bước (khi `n` gấp đôi, thời gian tăng khoảng ~4 lần); gọi `remove_first()` `n` lần mỗi lần $O(1)$ nên tăng tuyến tính (~2 lần khi `n` gấp đôi) |

Phiên bản Python, máy đo: Python 3.14 trên Windows (máy cá nhân của người dùng; chạy trực tiếp chức năng `4` trong `main.py` để ghi số đo thực tế của máy):

| n | pop(0) (ms) | remove_first (ms) |
|---|---|---|
| 10.000 | *(chạy chức năng 4 để ghi số đo máy)* | *(chạy chức năng 4 để ghi số đo máy)* |
| 20.000 | *(chạy chức năng 4 để ghi số đo máy)* | *(chạy chức năng 4 để ghi số đo máy)* |
| 40.000 | *(chạy chức năng 4 để ghi số đo máy)* | *(chạy chức năng 4 để ghi số đo máy)* |

## 4. Bộ nhớ

* **Kích thước mỗi phần tử (`memory_per_item()`):** Mỗi ô tham chiếu trong `list` tốn `8 byte` trên kiến trúc 64-bit (`(sys.getsizeof([0] * 1000) - sys.getsizeof([])) / 1000`), còn mỗi `Node` tốn nhiều hơn (`sys.getsizeof(Node(0)) + sys.getsizeof(Node(0).__dict__)`, thường khoảng `152 byte` tùy phiên bản Python) vì `Node` là một object Python đầy đủ mang header đối tượng, con trỏ kiểu và bảng thuộc tính (`value`, `next`) thay vì chỉ là một con trỏ tham chiếu trong mảng con trỏ của `list`.
* **Chênh lệch với `40.000` lệnh:** Nếu chênh lệch là `144 byte/phần tử` (`152 - 8`), với `40.000` lệnh tổng chênh lệch là `40.000 * 144 = 5.760.000 byte`, tương đương `5.760.000 / 1024 = 5.625 KiB` (~`5,49 MiB`).

## 5. Kết luận

* Danh sách liên kết đơn có `head`, `tail`, `size` đánh đổi thêm vài MiB bộ nhớ (`~5,625 KiB` cho `40.000` lệnh ở mức chênh `144 byte/node`) để đạt độ phức tạp $O(1)$ cho cả `add_last` và `remove_first`, tránh hiện tượng xử lý chậm dần theo cấp số nhân ($O(n^2)$) khi xả hàng chục nghìn lệnh cuối ngày.
* Với bài toán xử lý lệnh chuyển tiền chờ liên ngân hàng theo thứ tự FIFO của Agribank, việc dùng `OrderLine` (`head`, `tail`, `size`) hiệu quả và ổn định hơn hẳn so với `list.pop(0)`.