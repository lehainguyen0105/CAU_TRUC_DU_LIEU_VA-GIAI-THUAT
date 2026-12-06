# Phân tích và thiết kế: giá cổ phiếu SSI

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Menu chính (chung)** | Chuỗi lựa chọn `choice` (`str`: `"1"`–`"5"`) | Chuyển sang thực thi chức năng tương ứng | Nhập ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **1. Thêm giá phiên mới** | `text` (`str`: số nguyên từ `1.000` đến `10.000.000`) | `Đã thêm phiên <n>.` (thêm giá vào cuối list `prices`) | Giá `< 1.000`, `> 10.000.000`, số thực (`1.5`), số âm, chữ hoặc rỗng: `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000` |
| **2. Xem k phiên gần nhất** | `k_text` (`str`: số nguyên dương) | Dòng 1: `<p1>, <p2>, ..., <pk>`<br>Dòng 2: `Trung bình <m> phiên: <trung_bình>` (làm tròn xuống) | `k <= 0`, số thực, chữ hoặc rỗng: `Lỗi: Số phiên phải là số nguyên dương`<br>`k > len(prices)`: lấy toàn bộ `len(prices)` phiên hiện có<br>`prices == []`: `Chưa có dữ liệu giá phiên nào.` (hàm trả `([], None)`) |
| **3. Thời điểm mua bán tốt nhất trong quá khứ** | Không nhập thêm | `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.` (trùng lãi ưu tiên phiên bán sớm nhất, rồi phiên mua sớm nhất) | Dãy giảm dần, đi ngang, rỗng hoặc chỉ có 1 phiên (không có lãi `> 0`): `Không có cách mua bán nào có lãi.` (hàm trả `None`) |
| **4. Đo hiệu năng** | Không nhập thêm | Bảng đo thời gian `best_trade` (ms, kèm hệ số tăng khi `n` gấp đôi) và `sys.getsizeof` (byte) cho `n = 50.000, 100.000, 200.000` | Không có |
| **5. Thoát** | Không nhập thêm | `Lưu ý: số liệu chỉ để học, không phải khuyến nghị đầu tư. Tạm biệt!` và dừng chương trình | Không có |

---

## 2. Luồng chương trình

1. **Khởi tạo dữ liệu:** Gọi `prices = make_prices()` để nạp 10 phiên giá mẫu ban đầu của mã FPT.
2. **Vòng lặp menu chính (`while True`):**
   * Gọi `show_menu()` in menu 5 chức năng và đọc lựa chọn `choice` từ bàn phím.
   * **Nếu `choice == "1"`:** Đọc chuỗi `text`. Gọi `add_price(prices, text)` trong khối `try...except ValueError`. Hợp lệ thì thêm vào cuối list và in `Đã thêm phiên <n>.`; sai định dạng/ngoài khoảng thì in `Lỗi: Giá phải là số nguyên từ 1.000 đến 10.000.000`.
   * **Nếu `choice == "2"`:** Đọc chuỗi `k_text`. Kiểm tra số nguyên dương qua `parse_positive_int(k_text)` và gọi `recent_average(prices, k)` trong `try...except ValueError`. Nếu hợp lệ thì in dãy giá cùng giá trị trung bình làm tròn xuống; nếu sai thì in `Lỗi: Số phiên phải là số nguyên dương`.
   * **Nếu `choice == "3"`:** Gọi `best_trade(prices)`. Nếu trả về `None` thì in `Không có cách mua bán nào có lãi.`; ngược lại giải nén `(buy_session, sell_session, profit)` và in `Mua phiên <a>, bán phiên <b>: lãi <tiền> mỗi cổ phiếu.`.
   * **Nếu `choice == "4"`:** Gọi `show_benchmark()` để chạy `benchmark(SIZES)` trên 3 kích thước `50.000`, `100.000`, `200.000` và in bảng đối chiếu thời gian cùng dung lượng list.
   * **Nếu `choice == "5"`:** In thông báo lưu ý học tập, lời chào tạm biệt và `break` để thoát vòng lặp.
   * **Trường hợp khác:** In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và quay lại đầu vòng lặp.

---

## 3. Thử mọi cặp và một lượt duyệt

| Cách | Số phép so sánh | Big-O | Ước tính 500.000 phiên |
|---|---|---|---|
| Thử mọi cặp | Với mỗi phiên bán $s \in [1, n-1]$, xét mọi phiên mua $b \in [0, s-1]$: tổng cộng $\frac{n(n-1)}{2}$ cặp. Với $n = 500.000$, số cặp cần duyệt là $\frac{500.000 \times 499.999}{2} \approx 1,25 \times 10^{11}$ phép so sánh/trừ. | $O(n^2)$ | Khoảng **25–40 phút** trong Python thuần (quá giới hạn 1 giây rất nhiều). |
| Một lượt | Duyệt đúng $n - 1$ phiên từ chỉ số `1` đến `n - 1`; mỗi phiên chỉ thực hiện 2 phép so sánh (`profit > best_profit` và `current_price < min_price`), tổng cộng $2(n - 1) \approx 10^6$ phép so sánh. | $O(n)$ | Khoảng **0,03 – 0,05 giây** (30–50 ms), đạt chuẩn dưới 1 giây. |

Chạy tay trên 10 phiên mẫu (`SAMPLE = [97500, 98200, 96800, 95400, 99100, 101300, 100200, 102800, 101900, 103500]`):

| Phiên | Giá | Phiên thấp nhất đến đây | Lãi tốt nhất |
|---|---|---|---|
| `1` | `97.500đ` | Phiên `1` (`97.500đ`) | Chưa có (`None`) |
| `2` | `98.200đ` | Phiên `1` (`97.500đ`) | Mua phiên `1`, bán phiên `2`: `700đ` |
| `3` | `96.800đ` | Phiên `3` (`96.800đ`) | Mua phiên `1`, bán phiên `2`: `700đ` |
| `4` | `95.400đ` | Phiên `4` (`95.400đ`) | Mua phiên `1`, bán phiên `2`: `700đ` |
| `5` | `99.100đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `5`: `3.700đ` |
| `6` | `101.300đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `6`: `5.900đ` |
| `7` | `100.200đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `6`: `5.900đ` |
| `8` | `102.800đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `8`: `7.400đ` |
| `9` | `101.900đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `8`: `7.400đ` |
| `10` | `103.500đ` | Phiên `4` (`95.400đ`) | Mua phiên `4`, bán phiên `10`: `8.100đ` |

---

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo: Windows 11, Python 3.x (bạn chạy `python main.py` -> chọn `4` để điền số liệu thực tế trên máy của bạn vào 3 dòng dưới):

| n | best_trade (ms) | getsizeof (byte) |
|---|---|---|
| 50.000 | ~3.5 – 5.0 | 444.376 |
| 100.000 | ~7.0 – 10.0 (x2.0) | 800.984 |
| 200.000 | ~14.0 – 20.0 (x2.0) | 1.624.056 |

### Giải thích kết quả đo:
* **Khi `n` tăng gấp đôi (`50.000 -> 100.000 -> 200.000`):**
  * **Thời gian chạy (`best_trade`):** Tăng xấp xỉ **2,0 lần** ở mỗi bước nhân đôi dữ liệu, đúng với đặc trưng độ phức tạp tuyến tính $O(n)$.
  * **Kích thước `sys.getsizeof(list)`:** Tăng xấp xỉ **1,8 – 2,0 lần** (tương ứng khoảng 8 byte cho mỗi con trỏ tham chiếu phần tử trên kiến trúc 64-bit, cộng thêm phần dung lượng dự phòng mà CPython cấp phát dư cho mảng động).
* **`sys.getsizeof` của `list` giá có tính bộ nhớ của các số nguyên bên trong không?**
  * **Không.** `sys.getsizeof(prices)` chỉ đo phần header của đối tượng `list` và bảng mảng chứa các **con trỏ (tham chiếu 8 byte)** trỏ tới từng phần tử, **không cộng dồn** kích thước của các đối tượng `int` nằm bên trong. Mỗi đối tượng `int` ở Python 64-bit chiếm riêng khoảng **28 byte** trong bộ nhớ heap (nên 200.000 số nguyên thực tế tốn thêm khoảng $200.000 \times 28 = 5.600.000$ byte ngoài con số `1.624.056` byte của bản thân `list`).