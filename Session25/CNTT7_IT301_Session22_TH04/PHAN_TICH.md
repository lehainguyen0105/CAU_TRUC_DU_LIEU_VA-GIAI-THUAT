# Phân tích và thiết kế: nhập lô mã đơn Ahamove

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem các mã đã nhập | Lựa chọn `1` (`str`) | `<stt>. <mã>` và `Có <n> mã` | Kho rỗng: `Có 0 mã` |
| 2. Kiểm tra lô | Chuỗi mã cách nhau `,` (`str`) | `Lô <n> mã: không có mã lặp` hoặc `Lô <n> mã: mã thứ <j> lặp lại mã thứ <i> (<mã>)` | `Lỗi: Lô không có mã nào`; `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 3. Nhập lô | Chuỗi mã cách nhau `,` (`str`) | `Đã nhập <a> mã, bỏ <b> mã trùng` (+ `Mã bị bỏ: ...` nếu có) | Sai dạng hoặc rỗng thì không nhập mã nào; giữ thứ tự gặp ở `skipped` |
| 4. Tra một mã | 1 mã đơn (`str`) | `Mã <mã> ở vị trí <i>` hoặc `Chưa có mã <mã>` | `Lỗi: Mã đơn không hợp lệ: <chuỗi>` |
| 5. Thoát | Lựa chọn `5` (`str`) | `Hệ thống có <n> mã. Tạm biệt!` | Thoát vòng lặp sạch |
| Menu sai | Khác `1..5` (`str`) | — | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `stock = make_stock()`, `known = set(stock)`, `positions = {code: idx for idx, code in enumerate(stock, start=1)}`.
2. Lặp `show_menu()` -> đọc `choice` bằng `match choice`:
   - `1`: in danh sách `stock` và `Có <n> mã`.
   - `2`: `parse_batch` -> `first_duplicate` -> in kết quả.
   - `3`: `parse_batch` -> `import_batch` -> đồng bộ `positions` -> in số đã nhập / `Mã bị bỏ`.
   - `4`: `position_of` -> in vị trí hoặc `Chưa có mã <mã>`.
   - `5`: in tổng kết và `break`.
   - `_`: in thông báo lựa chọn không hợp lệ.

## 3. Các bước, lưu đồ của first_duplicate; chạy tay

- **B1:** `seen = {}`.
- **B2:** Duyệt `idx, code` trong `enumerate(codes, start=1)`.
- **B3:** Nếu `code in seen`, trả `(seen[code], idx)`.
- **B4:** Nếu chưa có, gán `seen[code] = idx`. Hết vòng lặp trả `None`.

```text
[Bắt đầu] -> seen = {} -> còn (idx, code)?
                          |-- Không --> trả None -> [Kết thúc]
                          |-- Có
                               v
                       code in seen?
                       |-- Có  --> trả (seen[code], idx) -> [Kết thúc]
                       |-- Không -> seen[code] = idx -> quay lại B2