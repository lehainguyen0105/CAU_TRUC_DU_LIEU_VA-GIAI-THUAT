# Phân tích và thiết kế: ghép phụ kiện theo ngân sách FPT Shop

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem danh mục | Lựa chọn `1` (`str`) | `<stt>. <mã> \| <tên> \| <giá>` và `Có <n> phụ kiện` | Rỗng: `Có 0 phụ kiện` |
| 2. Ghép vừa đúng ngân sách | Số tiền `1000..50000000` (`str`) | `<ngân sách>: <cặp>, <s> bước` hoặc `không có hai món nào vừa đúng, <s> bước` | `Lỗi: Số tiền phải là số nguyên từ 1000 đến 50000000`; không ghép tự thân |
| 3. Ghép sát ngân sách nhất | Số tiền `1000..50000000` (`str`) | `<ngân sách>: <cặp>, còn dư <số tiền>` | `không đủ mua hai món` (nếu `< 2` món hoặc tổng nhỏ nhất vượt ngân sách) |
| 4. Thêm phụ kiện | Giá, mã `FSxxx`, tên `1..40` ký tự | `Đã thêm <mã> ở vị trí <i>` (1-based) | `Lỗi: Mã phụ kiện phải có dạng FS và 3 chữ số`; `Mã phụ kiện đã có: <mã>`; `Tên phụ kiện phải có từ 1 đến 40 ký tự` |
| 5. Thoát | Lựa chọn `5` (`str`) | `Danh mục có <n> phụ kiện. Tạm biệt!` | Dừng vòng lặp sạch |
| Menu sai | Khác `1..5` (`str`) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `catalog = make_catalog()` và `codes = {item[1] for item in catalog}`.
2. Lặp `show_menu()` -> đọc `choice` bằng `match choice`:
   - `1`: in danh mục và `Có <n> phụ kiện`.
   - `2`: `check_amount` -> `exact_pair` -> in kết quả kèm số bước.
   - `3`: `check_amount` -> `closest_pair` -> in cặp và số tiền dư.
   - `4`: `add_item` -> in `Đã thêm <mã> ở vị trí <pos + 1>`.
   - `5`: in tổng kết và `break`.
   - `_`: in thông báo lựa chọn không hợp lệ.

## 3. Các bước, lưu đồ của exact_pair; chạy tay

- **B1:** `lo = 0`, `hi = len(catalog) - 1`, `steps = 0`.
- **B2:** Lặp khi `lo < hi`: tăng `steps += 1`, tính `total = catalog[lo][0] + catalog[hi][0]`.
- **B3:** Nếu `total == budget`, trả `(catalog[lo], catalog[hi]), steps`.
- **B4:** Nếu `total < budget`, `lo += 1`; ngược lại `hi -= 1`. Hết vòng lặp trả `None, steps`.

```text
[Bắt đầu] -> lo=0, hi=n-1, steps=0 -> lo < hi?
                                       |-- Không --> trả None, steps
                                       |-- Có
                                            v
                                    steps += 1; total = p[lo] + p[hi]
                                    |-- == budget --> trả (p[lo], p[hi]), steps
                                    |-- < budget  --> lo += 1 -> quay lại B2
                                    |-- > budget  --> hi -= 1 -> quay lại B2