# Phân tích và thiết kế: đơn thuốc An Khang

## 1. Input / Output

Quy ước chuẩn hóa:
* Số điện thoại: loại bỏ khoảng trắng (`"".join(phone.split())`), hợp lệ khi bắt đầu bằng `"0"` và gồm đúng 10 chữ số ASCII (`0-9`).
* Dòng thuốc: tách theo dấu phẩy `,`, bỏ khoảng trắng hai đầu mỗi dòng, dạng `<MÃ> x<SỐ_LƯỢNG>` (mã thuốc viết hoa, gồm 2–8 ký tự chữ hoặc số; số lượng nguyên từ `1` đến `10`; không lặp mã thuốc trong cùng một đơn).

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **1. Tạo đơn** | `phone: str`, `items_text: str` | `Đã tạo đơn DTxxxx.` (tạo mã đơn tăng dần liên tục) | • SĐT sai: `Lỗi: Số điện thoại phải gồm 10 chữ số, bắt đầu bằng 0`<br>• Dòng thuốc rỗng/thiếu `x`/mã sai/SL ngoài `[1, 10]`: `Lỗi: Dòng thuốc sai dạng: <phần sai>`<br>• Thuốc lặp (kể cả khác kiểu chữ, ví dụ `PARA x1, para x3`): `Lỗi: Thuốc lặp trong đơn: <MÃ>`<br>• Đơn lỗi không tăng mã đơn (`book["next"]` giữ nguyên) |
| **2a. Tra cứu — Danh sách đơn** | `phone: str` | `Các đơn: DT0001, DT0003` (theo thứ tự tạo) | • Khách chưa có đơn hoặc đã hủy hết đơn: `Lỗi: Khách <số> chưa có đơn` |
| **2b. Tra cứu — Thuốc mua nhiều nhất** | `phone: str` | `Mua nhiều nhất: VITC (4)` (cộng số lượng mọi đơn; bằng nhau lấy mã xuất hiện trước) | • Khách chưa có đơn hoặc đã hủy hết đơn: `Lỗi: Khách <số> chưa có đơn` |
| **3. Hủy đơn** | `order_id: str` | `Đã hủy đơn của khách <số>.` | • Mã đơn không tồn tại hoặc đã hủy trước đó: `Lỗi: Không có đơn <MÃ>` |
| **4. Thoát** | Lựa chọn menu `4` | `Đang lưu <số_đơn> đơn. Tạm biệt!` | • Chọn sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.`<br>• Chọn sai menu phụ tra cứu: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. **Khởi tạo:** Gọi `make_book()` tạo sổ ban đầu gồm `orders` (`dict` mã đơn $\rightarrow$ thông tin đơn), `by_phone` (`dict` SĐT $\rightarrow$ `list` mã đơn theo thứ tự tạo), và `next` (`int` số thứ tự đơn kế tiếp, bắt đầu từ `4` sau 3 đơn mẫu `DT0001..DT0003`).
2. **Hiển thị menu chính (`1`–`4`):** Đọc lựa chọn người dùng (đã `.strip()`). Nếu ngoài `1..4`, báo lỗi và lặp lại menu.
3. **Chức năng 1 — Tạo đơn:**
   * Kiểm tra SĐT (10 chữ số, bắt đầu bằng `0`); nếu sai raises `ValueError` trước khi cấp mã đơn.
   * Tách chuỗi thuốc theo `,`, kiểm tra từng dòng `<MÃ> x<SL>` (mã 2–8 ký tự `[A-Z0-9]`, số lượng `1..10`); nếu sai raises `ValueError` trước khi cấp mã đơn.
   * Dùng `seen = set()` kiểm tra thuốc trùng trong đơn; nếu trùng raises `ValueError` trước khi cấp mã đơn.
   * Khi mọi điều kiện đều hợp lệ: sinh `order_id = f"DT{book['next']:04d}"`, tăng `book['next'] += 1`, lưu vào `book['orders'][order_id]`, và nối vào `book['by_phone'].setdefault(phone, []).append(order_id)`.
4. **Chức năng 2 — Tra cứu theo khách:**
   * Đọc SĐT và chọn `1` (danh sách đơn) hoặc `2` (thuốc mua nhiều nhất).
   * `orders_of(book, phone)`: chuẩn hóa SĐT và tra `book['by_phone'].get(phone)`; nếu rỗng raises `ValueError("Khách <số> chưa có đơn")`, ngược lại trả bản sao danh sách mã đơn theo thứ tự tạo.
   * `top_medicine(book, phone)`: lấy danh sách mã đơn của khách, duyệt từng đơn để cộng dồn số lượng từng thuốc vào `totals` (`dict` giữ thứ tự xuất hiện đầu tiên), rồi chọn thuốc có tổng lớn nhất (chỉ cập nhật khi `total_qty > best_qty` để giữ thuốc xuất hiện trước khi hòa).
5. **Chức năng 3 — Hủy đơn:**
   * Chuẩn hóa mã đơn (`strip().upper()`), xóa khỏi `book['orders']`; nếu không tồn tại raises `ValueError("Không có đơn <MÃ>")`.
   * Xóa mã đơn khỏi danh sách của khách trong `book['by_phone']` (xóa luôn khóa SĐT nếu danh sách trở nên rỗng), trả về SĐT của đơn.
6. **Chức năng 4 — Thoát:** In số đơn đang lưu và thoát vòng lặp.

## 3. Hai dict sau từng thao tác

Khởi tạo từ `make_book()`:
* `orders`: `DT0001` (`0912345678`: `PARA x2, VITC x1`), `DT0002` (`0987654321`: `AMOX x1`), `DT0003` (`0912345678`: `VITC x3`), `next = 4`.
* `by_phone`: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}`.

| Thao tác | `orders` | `by_phone` |
|---|---|---|
| Tra cứu danh sách đơn `0912345678` (chọn `1`) | Không đổi (`DT0001`, `DT0002`, `DT0003`) | Không đổi: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}` |
| Tra cứu thuốc mua nhiều nhất `0912345678` (chọn `2`) | Không đổi (`DT0001`, `DT0002`, `DT0003`) | Không đổi: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}` |
| Tạo đơn `0987654321` với `PARA x1, VITC x2, para x3` (lỗi lặp `PARA`) | Không đổi (chưa cấp mã đơn, `next` vẫn là `4`) | Không đổi: `{"0912345678": ["DT0001", "DT0003"], "0987654321": ["DT0002"]}` |
| Tạo đơn `098765432