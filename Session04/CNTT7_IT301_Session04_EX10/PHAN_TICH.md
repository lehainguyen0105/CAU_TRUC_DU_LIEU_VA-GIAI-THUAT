# Phân tích và thiết kế: định dạng số tiền trên biên lai

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `format_money` | `amount` (`int`) | Chuỗi ngăn cách từng nhóm 3 chữ số bằng `.` (vd: `1234567` $\rightarrow$ `"1.234.567"`, `45000` $\rightarrow$ `"45.000"`) | - **Dưới 1.000:** `0` $\rightarrow$ `"0"`, `7` $\rightarrow$ `"7"`, `950` $\rightarrow$ `"950"`<br>- **Nhóm có số 0 đầu:** `1005` $\rightarrow$ `"1.005"`, `1000005` $\rightarrow$ `"1.000.005"`<br>- **Số âm:** `-1500000` $\rightarrow$ `"-1.500.000"`, `-999` $\rightarrow$ `"-999"`<br>- **Số lớn:** `2500000000` $\rightarrow$ `"2.500.000.000"` |
| `receipt_line` | `name` (`str`), `amount` (`int`) | `"Chuyển tiền cho Nguyễn Văn An: 1.005.000đ"` (bỏ khoảng trắng thừa hai đầu và giữa các từ) | - **Tên trống / toàn dấu cách:** `"   "` $\rightarrow$ `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` |

## 2. Ba câu hỏi kiểm tra cho format_money

1. **Trường hợp cơ sở trả đúng chưa?**
   - Với `0 <= amount < 1000`: trả về `str(amount)`. Các số từ `0` đến `999` chỉ có 1 đến 3 chữ số nên giữ nguyên, không cần dấu chấm ngăn cách.
2. **Phần ghép từ kết quả nhỏ hơn ra sao?**
   - Với `amount >= 1000`: trả về `f"{format_money(amount // 1000)}.{amount % 1000:03d}"`. Nhóm 3 chữ số cuối luôn được đệm đủ 3 ký tự (`:03d`) để giữ các chữ số `0` ở đầu nhóm (như `005` hay `000`).
3. **Mỗi lần gọi có tiến về trường hợp cơ sở không?**
   - Có. Sau khi xử lý dấu âm ở đầu (nếu `amount < 0`), mỗi bước đệ quy chia nguyên `amount // 1000` làm giá trị giảm đi 1.000 lần (bớt 3 chữ số), chắc chắn tiến về đoạn `[0, 999]`.

## 3. Chạy tay format_money(1005000)

| Lời gọi | amount | Phần đầu | Ba chữ số cuối | Trả về |
|---|---|---|---|---|
| 1 | `1005000` | `1005` | `0` (`"000"`) | `"1.005.000"` |
| 2 | `1005` | `1` | `5` (`"005"`) | `"1.005"` |
| 3 (cơ sở) | `1` | — | — | `"1"` |

Bước làm cách viết nhanh ra `1.5.0`: Ở bước ghép chuỗi, lập trình viên cũ dùng trực tiếp `str(amount % 1000)` thay vì đệm đủ 3 chữ số (`:03d`). Do đó khi `amount % 1000` bằng `5` thì `str(5)` thành `"5"` (mất hai số `0` đầu), và khi bằng `0` thì `str(0)` thành `"0"`, khiến kết quả bị gộp thành `"1" + "." + "5" + "." + "0" = "1.5.0"`.

## 4. Xử lý số âm ở đâu

- **Vị trí xử lý:** Xử lý **trước khi đệ quy** (`if amount < 0: return "-" + format_money(-amount)`).
- **Lý do:**
  1. Nếu để vào phần ghép, phép chia nguyên và chia lấy dư của Python trên số âm cho kết quả lệch nhóm (ví dụ `-1005 // 1000 == -2` và `-1005 % 1000 == 995`), làm sai hoàn toàn con số.
  2. Nếu tách dấu `-` ngay từ đầu và truyền `-amount` (số dương) vào đệ quy, toàn bộ phần cơ sở và phần ghép phía sau chỉ cần xử lý duy nhất trên số không âm, không bao giờ xảy ra lỗi chèn dấu chấm giữa dấu `-` và chữ số (như `-.999`).

## 5. Số lời gọi với số có d chữ số

- **Số lời gọi đệ quy:** Một số nguyên không âm có $d$ chữ số cần đúng **$\lceil d / 3 \rceil$** lời gọi hàm (tương ứng $\lceil d / 3 \rceil - 1$ lần gọi đệ quy), vì mỗi bước cắt bớt 3 chữ số bên phải.
- **Có cần lo `RecursionError` không?** Không. Giới hạn ngăn xếp mặc định của Python là `1.000` tầng, tương đương với số tiền có lên tới **3.000 chữ số** ($10^{3000}$), vượt xa mọi giao dịch tài chính thực tế (ngay cả số hàng nghìn tỷ chỉ có 13–16 chữ số, tức chỉ dùng 5–6 tầng đệ quy).
- **So sánh với cách chuyển `str(amount)` rồi chèn dấu chấm từ phải sang:** Cách duyệt chuỗi không cần đệ quy (dùng vòng lặp `for` lùi từng bước 3 ký tự). *Ưu điểm:* không tốn bộ nhớ call stack; *nhược điểm:* phải quản lý chỉ số cắt chuỗi thủ công, dễ lệch chỉ số khi có dấu `-` ở đầu hoặc độ dài chuỗi không chia hết cho 3.

## 6. Độ phức tạp

- **Theo số chữ số $d$:** $O(d)$ — số lời gọi đệ quy là $\lceil d / 3 \rceil = O(d)$ và tại mỗi tầng chỉ thực hiện các phép toán số học và ghép nhóm 3 chữ số (nếu tính cả chi phí sao chép chuỗi tạo mới qua từng tầng thì tổng ký tự sao chép là $3 + 6 + \dots + d = O(d^2)$).
- **Theo giá trị $n$ của số tiền:** $O(\log n)$ (chính xác là $O(\log_{1000} n)$) — vì mỗi bước đệ quy chia $n$ cho `1000`.
- **Vì sao hai cách ghi đều đúng?** Vì số chữ số $d$ của một số nguyên dương $n$ tỉ lệ thuận với logarit của chính nó ($d = \lfloor \log_{10} n \rfloor + 1 = \Theta(\log n)$), nên $O(d)$ và $O(\log n)$ đều diễn tả cùng một cấp độ tăng trưởng của thuật toán.

### Bộ dữ liệu thử (phủ đủ 5 bẫy)

| STT | Lời gọi hàm | Bẫy kiểm tra | Kết quả mong đợi | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | `format_money(0)` | Bẫy 1: Số dưới 1.000 | `"0"` | `"0"` |
| 2 | `format_money(1005)` | Bẫy 2: Nhóm có số 0 ở đầu | `"1.005"` | `"1.005"` |
| 3 | `format_money(-1500000)` | Bẫy 3: Số âm nhiều nhóm | `"-1.500.000"` | `"-1.500.000"` |
| 4 | `format_money(-999)` | Bẫy 1 & 3: Số âm dưới 1.000 | `"-999"` | `"-999"` |
| 5 | `format_money(2500000000)` | Bẫy 4: Số rất lớn (hàng tỷ) | `"2.500.000.000"` | `"2.500.000.000"` |
| 6 | `receipt_line("   ", 20000)` | Bẫy 5: Tên người nhận trống | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` | `"Chuyển tiền cho Không rõ người nhận: 20.000đ"` |