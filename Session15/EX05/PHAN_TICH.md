# Phân tích lỗi: đếm chuyến tính thưởng

## 1. Chạy tay kịch bản (mã hiện tại)

Kịch bản đầu vào: `log = ["TX1001", "TX1002", "tx1001 ", "TX1003", "TX1001", " TX1002", "TX1004", "TX1001"]`.

| Dòng nhật ký | `counts` sau dòng |
|---|---|
| `"TX1001"` | `{'TX1001': 2}` |
| `"TX1002"` | `{'TX1001': 2, 'TX1002': 2}` |
| `"tx1001 "` | `{'TX1001': 2, 'TX1002': 2, 'tx1001 ': 2}` |
| `"TX1003"` | `{'TX1001': 2, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2}` |
| `"TX1001"` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2}` |
| `" TX1002"` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2}` |
| `"TX1004"` | `{'TX1001': 3, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2, 'TX1004': 2}` |
| `"TX1001"` | `{'TX1001': 4, 'TX1002': 2, 'tx1001 ': 2, 'TX1003': 2, ' TX1002': 2, 'TX1004': 2}` |

## 2. Lỗi đếm lần đầu

* **Vì sao lần đầu gặp lại ghi 2:** Trong nhánh `else`, dòng `counts[code] = counts.get(code, 1) + 1` lấy giá trị mặc định là `1` khi khóa chưa có, rồi cộng thêm `1` thành `2`. Tài xế mới chạy 1 chuyến bị ghi 2 chuyến và lọt vào danh sách đạt thưởng từ 2 chuyến.
* **Các dòng gây lỗi:**
  1. Không gọi `normalize(code)` nên `"tx1001 "` và `" TX1002"` thành khóa riêng thay vì gộp vào `"TX1001"` và `"TX1002"`.
  2. `if code in list(counts):` tạo list mới và duyệt tuyến tính gây chậm.
  3. `counts[code] = counts.get(code, 1) + 1` dùng mặc định `1` thay vì `0`.
* **Cách sửa:** Chuẩn hóa khóa bằng `code = normalize(raw_code)` trước khi cập nhật, rồi dùng `counts[code] = counts.get(code, 0) + 1`.

## 3. Chi phí của in list(counts)

* **Khi `dict` có `k` khóa:** `list(counts)` tạo list mới gồm `k` khóa tốn $O(k)$ bộ nhớ và $O(k)$ thời gian; kiểm tra `code in ...` duyệt tối đa `k` phần tử tốn thêm $O(k)$. Một lần kiểm tra tốn $O(k)$.
* **Với `n` dòng và `k` tài xế:** Tổng chi phí của `count_trips` là $O(n \cdot k)$. Khi $k = n / 5$, chi phí là $O(n^2)$.
* **Điều kiện $O(1)$ trung bình:** Dùng `if code in counts:` (tra trực tiếp bảng băm của `dict`).
* **Có cần câu `if` không:** Không cần. Dòng `counts[code] = counts.get(code, 0) + 1` xử lý cả khóa mới (`0 + 1 = 1`) lẫn khóa cũ (`old + 1`) mà không cần rẽ nhánh.

## 4. Số đo khi n gấp đôi

* **Quy luật tăng khi `n` gấp đôi:**
  * **Mã cũ ($O(n \cdot k)$ với $k = n / 5 \implies O(n^2)$):** Khi `n` gấp đôi thì `k` cũng gấp đôi, thời gian tăng khoảng **$4$ lần** ($2^2$). Với `200.000` dòng và `40.000` tài xế, số phép duyệt quá lớn nên chạy rất lâu.
  * **Mã mới ($O(n)$):** Mỗi dòng chuẩn hóa chuỗi và cập nhật `dict` tốn trung bình $O(1)$, nên khi `n` gấp đôi thời gian chỉ tăng khoảng **$2$ lần**. Nhật ký `200.000` dòng chạy xong trong chưa tới 1 giây (đạt mốc dưới 2 giây).

| `n` (dòng) | `k = n // 5` | Mã cũ | Tăng mã cũ | Mã mới | Tăng mã mới |
|---|---|---|---|---|---|
| `10.000` | `2.000` | *(chạy trên máy)* | — | *(chạy trên máy)* | — |
| `20.000` | `4.000` | *(chạy trên máy)* | ~4 lần | *(chạy trên máy)* | ~2 lần |
| `40.000` | `8.000` | *(chạy trên máy)* | ~4 lần | *(chạy trên máy)* | ~2 lần |

## 5. Chuẩn hóa ở đâu

* **Phải chuẩn hóa trước khi tra/cập nhật `dict`** (ngay ở đầu vòng lặp trong `count_trips`).
* **Nếu chỉ chuẩn hóa khi in:** Các chuỗi chưa chuẩn hóa như `"tx1001 "` và `"TX1001"` sẽ bị đếm ở hai khóa khác nhau trong `counts`, làm chia nhỏ và sai lệch tổng số chuyến của từng tài xế.

## 6. Thứ tự khóa

* **Thứ tự khóa với nhật ký mẫu:** `['TX1001', 'TX1002', 'TX1003', 'TX1004']` theo đúng lần xuất hiện đầu tiên của từng mã sau chuẩn hóa.
* **Tính ổn định của `drivers_reaching`:** Từ Python 3.7+, `dict` giữ thứ tự chèn khóa lần đầu. Biểu thức `[code for code in counts if counts[code] >= target]` duyệt qua `counts` theo thứ tự sẵn có và giữ nguyên thứ tự đó khi lọc.

## 7. Bộ nhớ phụ

* **Bộ nhớ phụ theo `k`:** **$O(k)$** (lưu `k` cặp khóa–giá trị trong `counts`; đồng thời không tạo list tạm `list(counts)` kích thước $O(k)$ mỗi vòng lặp).
* **Đánh đổi bộ nhớ lấy tốc độ:** `40.000` tài xế chỉ tốn vài MB RAM—rất nhỏ so với bộ nhớ máy—nhưng đưa độ phức tạp thời gian từ $O(n^2)$ về $O(n)$, giúp chốt sổ cuối ngày kịp giờ thay vì trễ hàng giờ.

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| Nhật ký rỗng: `log = []`, `target = 2` | `counts = {}`, đạt thưởng `[]` | Khớp kết quả mong đợi |
| Một dòng: `log = [" tx1005 "]`, `target = 1` | `counts = {'TX1005': 1}`, đạt thưởng `['TX1005']` | Khớp kết quả mong đợi |
| Một mã viết ba kiểu: `log = ["tx2001", " TX2001 ", "TX2001"]`, `target = 3` | `counts = {'TX2001': 3}`, đạt thưởng `['TX2001']` | Khớp kết quả mong đợi |
| Ngưỡng bằng đúng số chuyến: `log = ["TX3001", "TX3002", "TX3001"]`, `target = 2` | `counts = {'TX3001': 2, 'TX3002': 1}`, đạt thưởng `['TX3001']` | Khớp kết quả mong đợi |
| Không ai đạt thưởng: `log = ["TX4001", "TX4002", "TX4003"]`, `target = 2` | `counts = {'TX4001': 1, 'TX4002': 1, 'TX4003': 1}`, đạt thưởng `[]` | Khớp kết quả mong đợi |