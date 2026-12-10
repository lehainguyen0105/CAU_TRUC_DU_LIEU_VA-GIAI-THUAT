# Phân tích và thiết kế: màn hình bếp Jollibee

**Sinh viên:** Lê Hải Nguyên — **Lớp:** N25DTCN039

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem màn hình | Chọn menu `'1'` (`str`) | In từng đơn `JBxxx \| <món>` theo thứ tự vào trước ở trên, cuối cùng in `Đang hiện <k>/6 đơn` | Khi màn hình rỗng in `(trống)` và `Đang hiện 0/6 đơn`; sau khi làm xong đơn (Bẫy 2) hoặc thêm ít hơn `N` (Bẫy 3), hiển thị đúng số lượng hiện có |
| 2. Thêm đơn | Chọn `'2'`, nhập tên món (`str`) | In `Đã thêm JBxxx: <tên món>.` (nếu trước đó đủ 6 đơn thì in thêm `<mã> rời màn hình.`) | Bẫy 1 (đủ 6 đơn): đẩy đơn cũ nhất ở đầu `deque`; Bẫy 2 (vừa làm xong đơn, còn chỗ): không in `<mã> rời màn hình.`; Bẫy 4 (rỗng, chỉ có khoảng trắng hoặc > 40 ký tự): in `Lỗi: Tên món phải có từ 1 đến 40 ký tự` |
| 3. Bếp làm xong đơn | Chọn `'3'`, nhập mã đơn (`str`, chấp nhận chữ thường như `jb004`) | Bỏ đơn khỏi màn hình và in `Đã xong JBxxx: <món>.` | Bẫy 4 (mã không có trên màn hình, ví dụ `JB001` đã rời hoặc `jb999`): in `Lỗi: Đơn <MÃ> không có trên màn hình`, không làm thay đổi màn hình |
| 4. Đo ba cách giữ N đơn gần nhất | Chọn `'4'` (chạy sẵn với $m = 20.000$ và $N \in \{1.000, 2.000, 4.000\}$) | In bảng `n \| del items[0] (ms) \| cắt lát (ms) \| deque (ms)` | Bẫy 3 ($m < N$): cả ba cách đều giữ đủ $m$ phần tử theo đúng thứ tự thêm vào |
| 5. Thoát | Chọn `'5'` (`str`) | In `Bếp đóng ca. Tạm biệt!` và kết thúc chương trình | Bẫy 4 (nhập sai menu như `x`, `0`, `9`, Enter rỗng): in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và lặp lại menu |

## 2. Luồng chương trình

1. Khởi tạo màn hình mẫu `board = make_board()` gồm 5 đơn (`JB001` đến `JB005`) lưu trong `deque(maxlen=6)`.
2. Lặp vô hạn hiển thị `show_menu()` và đọc chuỗi lựa chọn từ người dùng:
   - Nếu chọn `1`: duyệt `board.orders` in danh sách đơn (hoặc `(trống)`) và dòng `Đang hiện <len(board.orders)>/6 đơn`.
   - Nếu chọn `2`: đọc tên món, gọi `add_order(board, text)` trong khối `try...except ValueError`. Nếu hợp lệ, in `Đã thêm <mã>: <món>.` và in `<mã cũ> rời màn hình.` nếu `evicted` khác `None`.
   - Nếu chọn `3`: đọc mã đơn, gọi `finish(board, text)` trong khối `try...except ValueError`. Nếu hợp lệ, in `Đã xong <mã>: <món>.`.
   - Nếu chọn `4`: gọi `bench_window((1000, 2000, 4000))` và in bảng số đo thời gian (ms).
   - Nếu chọn `5`: in `Bếp đóng ca. Tạm biệt!` và `break` khỏi vòng lặp.
   - Trường hợp khác: in `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`.

## 3. Ba cách giữ N phần tử gần nhất

| Cách | Mỗi lần thêm (Big-O theo N) | m lần thêm |
|---|---|---|
| del items[0] | $O(N)$ (xóa phần tử đầu `list` phải dịch toàn bộ $N - 1$ phần tử phía sau sang trái) | $O(m \cdot N)$ |
| cắt lát | $O(N)$ (`items[-N:]` cấp phát `list` mới và sao chép $N$ phần tử ở mỗi bước) | $O(m \cdot N)$ |
| deque(maxlen) | $O(1)$ (`append` ở cuối và tự đẩy phần tử đầu ở hai đầu danh sách liên kết khối) | $O(m)$ |

Phiên bản Python, máy đo: Python 3.14 (Windows) — chạy `python main.py` chọn chức năng `4` để điền số đo thực tế trên máy của bạn:

| N | del items[0] (ms) | cắt lát (ms) | deque (ms) |
|---|---|---|---|
| 1.000 | *(điền từ máy)* | *(điền từ máy)* | *(điền từ máy)* |
| 2.000 | *(điền từ máy)* | *(điền từ máy)* | *(điền từ máy)* |
| 4.000 | *(điền từ máy)* | *(điền từ máy)* | *(điền từ máy)* |

*(Nhận xét khi $N$ gấp đôi từ 1.000 $\rightarrow$ 2.000 $\rightarrow$ 4.000: cột `del items[0]` và `cắt lát` tăng xấp xỉ **2 lần** mỗi bước do chi phí $O(N)$ tuyến tính theo kích thước cửa sổ, trong khi cột `deque` gần như **không đổi (~