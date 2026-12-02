# Phân tích và thiết kế: tiết kiệm tích lũy Techcombank

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| **Chọn menu (chung)** | Chuỗi lựa chọn `choice` (`str`: `"1"`–`"5"`) | Chuyển sang thực thi chức năng tương ứng | Nhập ngoài `"1"`–`"5"`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| **1. Nhập tiền gửi và lãi suất** | Tiền gửi (`str` -> `int`: `1.000.000`–`10.000.000.000`); Lãi suất (`str` -> `int` điểm cơ bản: `0`–`2000`, tối đa 2 chữ số thập phân) | `Đã lưu: gửi <tiền>, lãi <lãi suất>%/năm.` | Tiền sai: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi suất sai: `Lỗi: Lãi suất phải từ 0 đến 20 (%/năm), tối đa 2 chữ số thập phân` |
| **2. Số dư sau n tháng** | Số tháng `months` (`str` -> `int`: `1`–`600`) | `Sau <n> tháng: <tiền>` | Chưa làm chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Tháng sai: `Lỗi: Số tháng phải là số nguyên từ 1 đến 600.` |
| **3. Số tháng để đạt mục tiêu** | Số tiền mục tiêu `target` (`str` -> `int`: `1.000.000`–`10.000.000.000`) | `Cần <k> tháng để đạt <tiền>.` (nếu `target <= principal`, trả về `0` tháng) | Chưa làm chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Mục tiêu sai định dạng/khoảng: `Lỗi: Số tiền phải là số nguyên từ 1.000.000 đến 10.000.000.000`<br>Lãi 1 tháng bằng `0`: `Lỗi: Số dư không tăng, không bao giờ đạt mục tiêu`<br>Vượt 600 tháng: `Lỗi: Cần hơn 600 tháng để đạt mục tiêu` |
| **4. Bảng số dư cuối mỗi năm** | Số năm `years` (`str` -> `int`: `1`–`50`) | In từng dòng từ năm `1` đến `years`: `Năm <i>: <tiền>` | Chưa làm chức năng 1: `Chưa nhập tiền gửi và lãi suất (chức năng 1).`<br>Năm sai: `Lỗi: Số năm phải là số nguyên từ 1 đến 50.` |
| **5. Thoát** | Không nhập thêm | `Cảm ơn quý khách. Hẹn gặp lại!` và kết thúc chương trình | Không có |

---

## 2. Luồng chương trình

1. **Khởi tạo trạng thái:** Đặt hai biến `principal = None` và `rate_bps = None` để đánh dấu khách chưa nhập thông tin gửi tiết kiệm.
2. **Vòng lặp menu chính (`while True`):**
   * Hiển thị bảng 5 chức năng (`show_menu()`) và đọc chuỗi lựa chọn `choice`.
   * **Nếu `choice == "1"`:** Đọc lần lượt tiền gửi và lãi suất, kiểm tra hợp lệ qua `parse_money` và `parse_rate`. Nếu cả hai đều hợp lệ thì cập nhật `principal`, `rate_bps` và in xác nhận; nếu có `ValueError` thì in `Lỗi: <thông báo>` và giữ nguyên trạng thái cũ.
   * **Nếu `choice` thuộc `{"2", "3", "4"}`:**
     * Kiểm tra `principal is None or rate_bps is None`. Nếu đúng, in `Chưa nhập tiền gửi và lãi suất (chức năng 1).` rồi quay lại đầu vòng lặp.
     * Nếu đã có dữ liệu: đọc tham số riêng của từng chức năng (`months`, `target`, hoặc `years`), gọi hàm đệ quy tương ứng (`balance_after`, `months_to_reach`, `yearly_table`) trong khối `try...except ValueError` và in kết quả (hoặc in `Lỗi: <thông báo>` nếu vi phạm ràng buộc/bẫy).
   * **Nếu `choice == "5"`:** In câu chào tạm biệt và dùng `break` để thoát vòng lặp.
   * **Trường hợp còn lại:** In thông báo lựa chọn không hợp lệ và lặp lại menu.

---

## 3. Ba hàm đệ quy

| Hàm | Trường hợp cơ sở | Bước đệ quy | Vì sao dừng |
|---|---|---|---|
| `balance_after` | `months <= 0`: trả về `principal` (số dư gốc ban đầu). | Gọi `prev = balance_after(principal, rate_bp, months - 1)` để lấy số dư cuối tháng trước, sau đó trả về `prev + (prev * rate_bp) // 120000`. | Tham số `months` nguyên dương giảm đi `1` sau mỗi lần gọi nên chắc chắn chạm mốc `0` sau đúng `months` bước. |
| `months_to_reach` | 1. `principal >= target`: trả về `months`.<br>2. `months >= 600`: báo `ValueError("Cần hơn 600 tháng để đạt mục tiêu")`.<br>3. `interest == 0`: báo `ValueError("Số dư không tăng, không bao giờ đạt mục tiêu")`. | Tính `interest = (principal * rate_bp) // 120000`, gọi `months_to_reach(principal + interest, rate_bp, target, months + 1)`. | Mỗi bước `months` tăng `1` và `principal` tăng ít nhất `1` đồng (do đã chặn `interest == 0`). Nếu chưa đạt `target` thì đến mốc `months == 600` cũng bị chặn dừng. |
| `yearly_table` | `years <= 0`: trả về danh sách rỗng `[]`. | Gọi `prev_years = yearly_table(principal, rate_bp, years - 1)`, lấy số dư cuối năm trước (hoặc `principal` nếu `years == 1`), tính tiếp 12 tháng bằng `balance_after(..., 12)` và nối vào cuối danh sách. | Tham số `years` nguyên dương giảm đi `1` sau mỗi lần gọi nên chắc chắn chạm `0` sau đúng `years` bước. |

---

## 4. Độ sâu đệ quy và giới hạn 600 tháng

* **Số tầng gọi tối đa của `months_to_reach`:** Hàm cần tối đa **601 tầng gọi** (tương ứng giá trị `months` chạy từ `0` đến `600`; tại tầng thứ 601 với `months == 600`, nếu vẫn chưa đạt `target` thì hàm lập tức ném ngoại lệ `ValueError` và dừng).
* **Vì sao giới hạn 600 tháng giúp tránh `RecursionError`:**
  * Trình thông dịch Python mặc định giới hạn độ sâu ngăn xếp lời gọi hàm (`sys.getrecursionlimit()`) ở mức **1.000 tầng**.
  * Nếu không có giới hạn `MAX_MONTHS = 600`, các trường hợp mục tiêu quá lớn so với lãi suất (ví dụ lãi 0,01%/năm hoặc mục tiêu gấp hàng nghìn lần vốn gốc) sẽ tạo ra hàng nghìn đến hàng chục nghìn lời gọi đệ quy lồng nhau, làm