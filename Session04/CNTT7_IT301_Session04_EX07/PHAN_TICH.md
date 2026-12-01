# Phân tích lỗi: số dư tiết kiệm online

## 1. Chạy tay balance_after(10000000, 6, 3)

| Tầng (years) | Giá trị trả về | Lãi được tính trên |
|---|---|---|
| 1 | `10600000` | `10000000` (tiền gốc ban đầu) |
| 2 | `11200000` | `10000000` (tiền gốc ban đầu) |
| 3 | `11800000` | `10000000` (tiền gốc ban đầu) |

Vì sao năm 1 vẫn đúng: Ở năm đầu tiên (`years = 1`), số dư đầu năm chính bằng số tiền gốc ban đầu (`principal = 10000000`), nên phép tính lãi đơn `principal + principal * rate // 100` trùng khớp với số dư năm 1 của lãi kép.

## 2. Phần ghép đúng

- Phải lấy kết quả từ bài toán nhỏ hơn (`years - 1`) làm số dư đầu năm hiện tại rồi mới tính lãi:
  ```python
  prev_balance = balance_after(principal, rate, years - 1)
  return prev_balance + prev_balance * rate // 100