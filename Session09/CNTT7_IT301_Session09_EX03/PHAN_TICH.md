# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Xem danh sách — Toàn bộ** | Chọn `1` (`str`) | Chuỗi dạng `KH101 -> ... -> None` (`str`) và dòng `Tổng: <n> khách` (`str`) | Lựa chọn menu phụ khác `1`, `2`: `Lựa chọn không hợp lệ.` |
| **1. Xem danh sách — Một trang 3 khách** | Chọn `2` (`str`), sau đó vị trí bắt đầu (`str` chuyển sang `int`, đếm từ `1`) | Tối đa 3 dòng `<vt>. <mã>` (trang cuối bắt đầu ở `n - 1` chỉ có 2 dòng) | Không phải số nguyên: `Vị trí phải là số nguyên`; ngoài `1..n`: `Vị trí phải từ 1 đến <n>`; danh sách rỗng: `Danh sách đặt cọc đang trống` |
| **2. Khách đặt cọc (thêm cuối)** | Mã khách (`str`, chuẩn hóa bỏ khoảng trắng và viết hoa, dạng `KH` + 3 chữ số) | Xác nhận nhận cọc của `<mã>` tại vị trí `<n>` mới | Sai định dạng: `Mã khách phải có dạng KH và 3 chữ số`; đã tồn tại: `Khách <mã> đã có trong danh sách` |
| **3. Chèn khách ưu tiên** | Mã khách (`str`) và vị trí chèn (`str` chuyển sang `int`, từ `1` đến `n + 1`) | Xác nhận chèn `<mã>` vào vị trí `<pos>` | Kiểm tra mã trước: sai dạng `Mã khách phải có dạng KH và 3 chữ số`, trùng `Khách <mã> đã có trong danh sách`; vị trí không phải số nguyên `Vị trí phải là số nguyên`, ngoài `1..n+1` `Vị trí phải từ 1 đến <n+1>` |
| **4. Hủy suất theo vị trí** | Vị trí hủy (`str` chuyển sang `int`, từ `1` đến `n`) | Xác nhận hủy suất của `<mã>` tại vị trí `<pos>` | Danh sách rỗng: `Danh sách đặt cọc đang trống`; không phải số nguyên: `Vị trí phải là số nguyên`; ngoài `1..n`: `Vị trí phải từ 1 đến <n>` |
| **5. Thoát** | Chọn `5` (`str`) | Thông báo kết thúc và thoát vòng lặp CLI | Lựa chọn menu chính khác `1..5`: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Tạo danh sách liên kết đơn rỗng (`head = None`, `tail = None`), nạp dữ liệu mẫu `KH101` đến `KH105` bằng `add_last`.
2. **Vòng lặp menu chính:** In menu 1–5 và đọc lựa chọn của người dùng (không dừng chương trình khi nhập sai).
3. **Nhánh 1 (Xem danh sách):**
   - Đọc lựa chọn phụ (`1` hoặc `2`). Nếu khác `1` và `2` -> in `Lựa chọn không hợp lệ.` rồi quay về menu chính.
   - Nếu chọn `1` -> in `to_text()` và `Tổng: <count()> khách`.
   - Nếu chọn `2` -> kiểm tra danh sách có rỗng không, đọc vị trí bắt đầu (`1..n`), duyệt tới vị trí đó và lấy tối đa `3` khách liên tiếp (nếu bắt đầu ở `n - 1` sẽ chỉ lấy được `2` khách).
4. **Nhánh 2 (Khách đặt cọc):** Đọc mã khách -> chuẩn hóa (`strip().upper()`) -> kiểm tra định dạng `KH\d{3}` và kiểm tra trùng mã -> nối node mới vào sau `tail`, cập nhật `tail` (và `head` nếu danh sách đang rỗng).
5. **Nhánh 3 (Chèn khách ưu tiên):** Kiểm tra mã khách hợp lệ và chưa trùng trước -> đọc vị trí `1..n + 1` -> chèn node mới vào đúng vị trí (`pos == 1` cập nhật `head`; `pos == n + 1` nối sau `tail` và cập nhật `tail`; vị trí giữa nối `new.next = prev.next` rồi `prev.next = new`).
6. **Nhánh 4 (Hủy suất theo vị trí):** Nếu danh sách rỗng -> báo danh sách đang trống. Ngược lại đọc vị trí `1..n` -> gỡ node tương ứng (`pos == 1` dời `head` và đưa `tail` về `None` nếu danh sách trở nên rỗng; hủy node cuối thì cập nhật `tail` về node đứng trước nó).
7. **Nhánh 5 (Thoát):** In lời chào kết thúc và thoát khỏi vòng lặp `while`.

## 3. Sơ đồ con trỏ khi chèn, hủy

Quy ước chỉ số trong lớp đếm từ `0` (tương ứng vị trí người dùng `1` đến `n` hoặc `n + 1`).

- **Chèn vào vị trí 1 (chỉ số `0` — đầu danh sách):**
  - Trước: `head -> [KH101] -> [KH102] -> ... -> [KH105] -> None`, `tail -> [KH105]`
  - Thao tác: tạo `X`; gán `X.next = head`; cập nhật `head = X` (nếu danh sách rỗng trước đó thì gán thêm `tail = X`).
  - Sau: `head -> [X] -> [KH101] -> [KH102] -> ... -> [KH105] -> None`, `tail -> [KH105]`.

- **Chèn vào vị trí giữa (ví dụ vị trí `3`, chỉ số `2`):**
  - Trước: `... -> [prev] -> [curr] -> ...` (`prev` ở chỉ số `1`, `curr` ở chỉ số `2`).
  - Thao tác: gán `X.next = prev.next`, sau đó gán `prev.next = X`.
  - Sau: `... -> [prev] -> [X] -> [curr] -> ...` (`head` và `tail` không đổi).

- **Chèn vào vị trí `n + 1` (chỉ số `n` — sau `tail`):**
  - Trước: `... -> [KH105] -> None`, `tail -> [KH105]`.
  - Thao tác: gán `tail.next = X`, sau đó cập nhật `tail = X`.
  - Sau: `... -> [KH105] -> [X] -> None`, `tail -> [X]`.

- **Hủy vị trí `n` (chỉ số `n - 1` — cuối danh sách):**
  - Trước: `... -> [prev] -> [tail] -> None`.
  - Thao tác: nếu chỉ có 1 phần tử (`head is tail`) thì gán `head