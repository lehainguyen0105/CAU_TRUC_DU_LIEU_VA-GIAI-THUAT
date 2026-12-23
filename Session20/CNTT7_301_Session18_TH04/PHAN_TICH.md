# Phân tích lỗi: thứ tự gọi khách lên xe

## 1. Chạy tay mã hiện tại

Dữ liệu đầu vào ban đầu:
- `app = [("07:05", "V512"), ("07:20", "V430"), ("08:00", "V601")]`
- `counter = [("07:05", "V108"), ("07:40", "V220"), ("09:10", "V305")]`

| Vòng | app còn lại | counter còn lại | Cặp so sánh | result |
|---|---|---|---|---|
| 1 | `[("07:05","V512"), ("07:20","V430"), ("08:00","V601")]` | `[("07:05","V108"), ("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:05","V108")` (Sai) | `["V108"]` |
| 2 | `[("07:05","V512"), ("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:05","V512") <= ("07:40","V220")` (Đúng) | `["V108", "V512"]` |
| 3 | `[("07:20","V430"), ("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("07:20","V430") <= ("07:40","V220")` (Đúng) | `["V108", "V512", "V430"]` |
| 4 | `[("08:00","V601")]` | `[("07:40","V220"), ("09:10","V305")]` | `("08:00","V601") <= ("07:40","V220")` (Sai) | `["V108", "V512", "V430", "V220"]` |
| 5 | `[("08:00","V601")]` | `[("09:10","V305")]` | `("08:00","V601") <= ("09:10","V305")` (Đúng) | `["V108", "V512", "V430", "V220", "V601"]` |

Sau vòng `while`, hai vòng `for time, code in app:` đều duyệt `app` (lúc này đã rỗng) nên không nối thêm phần tử nào; `counter` còn `[("09:10", "V305")]` bị bỏ sót.

## 2. Lỗi cùng giờ đặt

- Điều kiện `app[0] <= counter[0]` so sánh cả tuple `(giờ, mã vé)`.
- Khi giờ bằng nhau (`"07:05" == "07:05"`), Python so tiếp mã vé (`"V512" <= "V108"` là `False`), khiến `V108` (quầy) lên trước `V512` (ứng dụng).
- Cách sửa: chỉ so sánh giờ đặt bằng chỉ số `app[i][0] <= counter[j][0]`.

## 3. Lỗi bỏ sót khách

- Hai dòng `for time, code in app:` lặp lại `app` thay vì nối phần dư của cả `app` và `counter`, làm `V305` bị bỏ lại bến.
- Nếu `counter` hết trước `app`, hai vòng `for` này vẫn vô tình vét hết `app` nên lỗi không lộ ra.

## 4. Lỗi sửa list vào và cách dùng chỉ số

- Gọi `pop(0)` làm rỗng `app` (`len == 0`) và chỉ chừa lại phần tử cuối của `counter` (`V305`, `len == 1`), làm sai báo cáo đối soát.
- Mỗi lần `pop(0)` phải dịch các phần tử còn lại sang trái, tốn $O(n)$ bước cho list dài $n$.
- Cách sửa: dùng hai con trỏ `i = 0`, `j = 0` đọc trực tiếp trên `app` và `counter` bằng chỉ số, sau đó nối phần dư bằng hai vòng `while i < len(app)` và `while j < len(counter)`.

## 5. Lỗi ứng với bước nào

- So cả tuple `app[0] <= counter[0]`: **B2/B3** (tiêu chí chọn phần tử nhỏ hơn khi so sánh hai đầu).
- Hai vòng `for` cuối đều duyệt `app`: **B5** (nối phần còn lại của cả hai dãy khi một bên hết).
- Dùng `pop(0)` làm biến dạng list vào: **B1/B3/B4** (duyệt/lấy phần tử bằng chỉ số trên đầu vào thay vì rút phá hủy).

## 6. Số phép so sánh và độ phức tạp

- Số phép so sánh giờ đặt trên kịch bản mẫu: **5** lần.
- Độ phức tạp thời gian: $O(n + m)$, với $n = \text{len}(app)$ và $m = \text{len}(counter)$.

## 7. Nếu đổi quy định cùng giờ

- Nếu đổi thành "cùng giờ thì khách quầy lên trước", sửa đúng 1 ký tự trong điều kiện so giờ từ `<=` thành `<` (`app[i][0] < counter[j][0]`).

## 8. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Kết quả sau khi sửa |
|---|---|---|
| Một nguồn rỗng: `app = []`, `counter = [("07:05", "V108"), ("08:00", "V200")]` | `["V108", "V200"]` | `["V108", "V200"]` |
| Cùng giờ ở đầu: `app = [("07:05", "V512")]`, `counter = [("07:05", "V108")]` | `["V512", "V108"]` | `["V512", "V108"]` |
| Quầy còn nhiều vé khi app hết: `app = [("07:00", "V500")]`, `counter = [("07:10", "V101"), ("07:20", "V102"), ("07:30", "V103")]` | `["V500", "V101", "V102", "V103"]` | `["V500", "V101", "V102", "V103"]` |
| App còn nhiều vé khi quầy hết: `app = [("07:00", "V500"), ("07:15", "V501"), ("07:30", "V502")]`, `counter = [("08:00", "V101")]` | `["V500", "V501", "V502", "V101"]` | `["V500", "V501", "V502", "V101"]` |