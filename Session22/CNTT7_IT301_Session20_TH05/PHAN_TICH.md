# Phân tích và thiết kế: sao kê BIDV

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem sao kê | Không nhập thêm (`stmt.rows`: `list[tuple]`) | Các dòng `ngày \| mã \| tiền \| nội dung` | Sổ rỗng không in dòng giao dịch |
| 2. Thêm giao dịch | `date_text`, `amount_text`, `note` (`str`) | `Đã thêm <mã> ở vị trí <i>` | Lỗi ngày / số tiền / nội dung -> không thêm, không tăng `next_no` |
| 3. Tra khoảng ngày | `start_text`, `end_text` (`str`) | Các giao dịch + `Có <k> giao dịch \| tiền vào <...> \| tiền ra <...>` | Khoảng ngược / ngày sai -> `Lỗi: ...`; không có GD -> `Có 0 giao dịch \| tiền vào 0đ \| tiền ra 0đ` |
| 4. Đo so sánh | `sizes`, `queries` (`tuple`, `int`) | Bảng `n \| duyệt cả sổ (ms) \| bisect (ms)` | Hạt giống cố định `20` để so sánh công bằng |
| 5. Thoát | Lựa chọn `5` | `Sổ có <n> giao dịch. Tạm biệt!` | Chọn sai menu -> `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Khởi tạo `stmt = Statement(make_rows())`.
2. In menu, nhận `choice`.
3. `1`: `show_rows(stmt.rows)`.
4. `2`: đọc ngày, số tiền, nội dung -> `stmt.add(...)` -> in vị trí hoặc `Lỗi: ...`.
5. `3`: đọc từ ngày, đến ngày -> `stmt.period(...)` & `stmt.summary(...)` -> in giao dịch + dòng tổng hoặc `Lỗi: ...`.
6. `4`: gọi `benchmark()` -> in bảng so sánh `period_scan` vs `bounds`.
7. `5`: in tổng số giao dịch và thoát.

## 3. Chọn bisect_left / bisect_right; bảng hai mốc

- **Ngày đầu khoảng (`start`):** `bisect_left(dates, start)` để lấy vị trí đầu tiên `>= start`.
- **Ngày cuối khoảng (`end`):** `bisect_right(dates, end)` để lấy vị trí ngay sau giao dịch cuối cùng `<= end`.
- **Thêm giao dịch (`date`):** `bisect_right(dates, date)` để giao dịch mới đứng sau mọi giao dịch cùng ngày đã có.

| Khoảng ngày (trên `make_rows()`) | `left` (`bisect_left`) | `right` (`bisect_right`) | Số giao dịch |
|---|---:|---:|---:|
| `2026-12-01` .. `2026-12-05` | 0 | 6 | 6 |
| `2026-12-06` .. `2026-12-07` | 6 | 6 | 0 |
| `2026-11-01` .. `2026-11-30` | 0 | 0 | 0 |

## 4. List dates song song

- `rows` chứa tuple 4 trường nên tìm trực tiếp bằng `bisect` sẽ phải bọc khóa hoặc so sánh tuple không thuần theo ngày; `dates` giữ riêng chuỗi ngày giúp `bisect` chạy trực tiếp trên mảng ngày gọn nhẹ.
- **Cái giá phải trả khi thêm giao dịch:** Mỗi lần `add` phải chèn đồng thời vào cả `self.rows` và `self.dates` (`list.insert` tốn $O(n)$), đổi lại các truy vấn khoảng ngày chỉ tốn $O(\log n)$[cite: 10, 13].

## 5. Số đo và Big-O

Phiên bản Python, máy đo: *(điền output `python --version` và cấu hình máy sau khi chạy thực tế trên máy của bạn)*

- **`period_scan`:** $O(n)$ mỗi lần tra (duyệt toàn bộ sổ).
- **`bounds`:** $O(\log n)$ mỗi lần tra (không vòng lặp).
- **Khi `n` gấp đôi:** Thời gian `period_scan` tăng xấp xỉ gấp đôi, còn `bounds` chỉ tăng thêm một hằng số nhỏ ($\log_2(2n) = \log_2 n + 1$).