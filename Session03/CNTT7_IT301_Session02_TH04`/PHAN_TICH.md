# Phân tích và thiết kế: bảng doanh số TGDĐ

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 (2 cách xem) | Lựa chọn `"1"` hoặc `"2"` (`str`) | Danh sách NV kèm STT theo bảng gốc (`1`) hoặc xếp giảm dần (`2`) | Bảng rỗng: `Chưa có nhân viên nào.` / Sai menu phụ: `Lựa chọn không hợp lệ.` |
| 2 (2 thao tác) | `"1"`: mã NV (`str`), doanh số (`str`); `"2"`: mã NV (`str`) | `Đã cập nhật: ...` hoặc `Đã xóa: ...` | Sai mã: `Lỗi: Không có nhân viên <MÃ>` / Sai số: `Lỗi: Doanh số phải là số nguyên dương` |
| 3 | Không nhập thêm | In 2 dòng `Cao nhất: ...` và `Thấp nhất: ...` (bằng nhau lấy người trước) | Bảng rỗng: `Chưa có nhân viên nào.` |
| 4 (2 thống kê) | `"1"`: ngưỡng KPI (`str`); `"2"`: không nhập thêm | `Đạt KPI <ngưỡng> triệu: x/y nhân viên.` hoặc `Doanh số trung bình: xx,x triệu` | Bảng rỗng: `Chưa có nhân viên nào.` / Sai KPI: `Lỗi: Ngưỡng KPI phải là số nguyên dương` |
| Menu chính, menu phụ | Chuỗi lựa chọn (`str`) | Vào chức năng tương ứng; `"5"` in `Đã chốt bảng doanh số. Tạm biệt!` | Sai menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` / Sai menu phụ: `Lựa chọn không hợp lệ.` |

## 2. Luồng chương trình

1. Khởi tạo `staff = make_staff()` (bản sao 5 nhân viên mẫu `NV01`–`NV05`).
2. Lặp `while True`, in menu chính (`1`–`5`) và đọc `choice`:
   - `"1"`: Nếu `staff` rỗng in `Chưa có nhân viên nào.`; ngược lại chọn `"1"` in bảng gốc, `"2"` in `ranking(staff)`.
   - `"2"`: Chọn `"1"` gọi `add_sales()`, `"2"` gọi `remove_staff()` trong `try...except ValueError` để bắt lỗi nhập liệu.
   - `"3"`: Gọi `best_and_worst(staff)`; nếu `None` in `Chưa có nhân viên nào.`, ngược lại in `Cao nhất` và `Thấp nhất`.
   - `"4"`: Nếu `staff` rỗng in `Chưa có nhân viên nào.`; ngược lại chọn `"1"` gọi `count_kpi()`, `"2"` gọi `average_sales()` (đổi dấu `.` thành `,`).
   - `"5"`: In `Đã chốt bảng doanh số. Tạm biệt!` và `break` thoát vòng lặp.
   - Khác: In `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` và hỏi lại.

## 3. Xếp hạng: sort() hay sorted()

- **`sort()`:** Sắp xếp trực tiếp trên list gốc (`in-place`), làm thay đổi thứ tự `staff` ban đầu, trả về `None`.
- **`sorted()`:** Trả về một list mới đã sắp xếp, **giữ nguyên thứ tự của `staff` ban đầu**, tốn thêm $O(n)$ bộ nhớ cho list mới.
- **Lựa chọn:** Dùng **`sorted(staff, key=lambda s: s[2], reverse=True)`** vì bảng gốc dùng để chấm công nên không được đổi thứ tự khi xem xếp hạng, đồng thời thuật toán Timsort của Python giữ nguyên thứ tự người đứng trước khi doanh số bằng nhau (`NV02` trước `NV04`).

## 4. Cao nhất và thấp nhất trong một lượt

| Cách | Big-O thời gian | Bộ nhớ phụ |
|---|---|---|
| Một lượt duyệt | $O(n)$ | $O(1)$ |
| Sắp xếp rồi lấy đầu, cuối | $O(n \log n)$ | $O(n)$ (dùng `sorted`) hoặc $O(1)$ (dùng `sort`) |

- Duyệt một lượt dùng 2 biến `best`, `worst` kiểm tra tuyến tính từ đầu đến cuối bảng ($O(n)$), nhanh hơn hẳn so với sắp xếp lại hàng trăm nghìn nhân viên ($O(n \log n)$) và không làm xáo trộn bảng gốc.