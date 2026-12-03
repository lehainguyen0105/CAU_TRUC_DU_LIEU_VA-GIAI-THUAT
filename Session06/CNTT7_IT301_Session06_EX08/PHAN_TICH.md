# Phân tích lỗi: ước lượng chi phí thao tác

## 1. Các tham chiếu phải dịch

Trên list `["A", "B", "C", "D", "E", "F"]` ($n = 6$):

| Thao tác | Tham chiếu phải dịch | Số lượng | Mã hiện tại |
|---|---|---|---|
| pop(0) | `B, C, D, E, F` dịch sang trái 1 ô (`1→0, 2→1, 3→2, 4→3, 5→4`) | `5` | `n - i = 6 - 0 = 6` (dư 1) |
| pop(5) | Không có phần tử nào sau `"F"` phải dịch | `0` | `n - i = 6 - 5 = 1` (dư 1) |
| insert(0, x) | `A, B, C, D, E, F` dịch sang phải 1 ô (`5→6, 4→5, 3→4, 2→3, 1→2, 0→1`) | `6` | `n - i - 1 = 6 - 0 - 1 = 5` (thiếu 1) |
| insert(6, x) | Không có phần tử nào phải dịch (ghi thẳng vào ô 6 ở cuối) | `0` | `n - i - 1 = 6 - 6 - 1 = -1` (ra số âm) |

* **Nguyên nhân chung:** Mã hiện tại viết ngược công thức giữa hai thao tác (`pop` đúng phải là $n - i - 1$, còn `insert` đúng phải là $n - i$).

---

## 2. pop(-1)

* **Mã hiện tại tính thế nào:** Chỉ kiểm tra điều kiện biên `-6 <= -1 < 6` nhưng không đổi chỉ số âm sang chỉ số dương tương ứng, sau đó thay thẳng `i = -1` vào công thức sai `n - i` nên ra `6 - (-1) = 7`.
* **Chỉ số cần đổi:** Với $i < 0$, phải quy đổi về chỉ số dương bằng `i = i + n`. Cụ thể `-1` trên list 6 phần tử phải đổi thành `-1 + 6 = 5` (phần tử cuối cùng), sau đó áp dụng công thức của `pop`: $6 - 5 - 1 = \mathbf{0}$ tham chiếu.

---

## 3. insert(99, x)

* **Vì sao ra số âm:** Mã hiện tại kẹp `i = 99` về `n = 6` đúng, nhưng lại tính theo công thức sai `n - i - 1 = 6 - 6 - 1 = -1`.
* **Kết quả sau khi kẹp và sửa công thức:** Sau khi kẹp `i = 99` về `n = 6`, áp dụng công thức đúng của `insert` là $n - i = 6 - 6 = \mathbf{0}$ tham chiếu.

---

## 4. queue_cost: vì sao gấp đôi; công thức đóng

* **Vì sao mã hiện tại lớn gần gấp đôi:** Mã cũ tính `k * shift_cost("pop", n, 0) = k * (n - 1)` (hoặc `k * n` do lỗi công thức `pop`), xem như lượt nào hàng cũng đủ `n` người. Thực tế, sau mỗi lần `pop(0)`, hàng ngắn đi 1 người nên số lượt dịch giảm dần theo từng bước: $(n - 1), (n - 2), \dots, 1, 0$ (trung bình mỗi lượt chỉ dịch $\frac{n - 1}{2}$ tham chiếu).
* **Công thức đóng khi phục vụ hết hàng ($k = n$):**
  $$T(n) = (n - 1) + (n - 2) + \dots + 1 + 0 = \frac{n(n - 1)}{2}$$
  Với $n = 200.000$: $T(200.000) = \frac{200.000 \times 199.999}{2} = \mathbf{19.999.900.000}$ tham chiếu.

---

## 5. Hàng 200.000 người: pop(0) và đảo một lần rồi pop()

* **Phục vụ lần lượt bằng `pop(0)`:**
  * Tổng số tham chiếu phải dịch: $199.999 + 199.998 + \dots + 0 = \mathbf{19.999.900.000}$ lần dịch.
  * Độ phức tạp: **$O(n^2)$**.
* **Đảo hàng một lần (`reverse()`) rồi phục vụ bằng `pop()`:**
  * Đảo ngược danh sách 1 lần duy nhất tốn $200.000 // 2 = \mathbf{100.000}$ phép hoán đổi; sau đó gọi `pop()` ở cuối 200.000 lần dịch **0** tham chiếu.
  * Độ phức tạp: **$O(n)$** (nhanh hơn gần 200.000 lần về số thao tác dịch chuyển).

---

## 6. Bộ dữ liệu thử

| Dữ liệu | Kết quả mong đợi | Sau khi sửa |
|---|---|---|
| `shift_cost("pop", 0, 0)` *(list rỗng)* | Báo `ValueError("chỉ số không hợp lệ")` | Báo `ValueError("chỉ số không hợp lệ")` |
| `shift_cost("pop", 6, -6)` *(chỉ số `-n`)* | `5` | `5` |
| `shift_cost("insert", 6, -99)` *(chỉ số rất âm)* | `6` | `6` |
| `queue_cost(5, 10)` *(`k` lớn hơn `n`)* | `10` | `10` |