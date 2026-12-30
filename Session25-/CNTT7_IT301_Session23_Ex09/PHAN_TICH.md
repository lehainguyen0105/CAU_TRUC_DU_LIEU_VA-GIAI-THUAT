# Phân tích và thiết kế: bảng test cho hàm lọc hàng sắp hết

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `groups_of` | `case`: `((stock, threshold), expected)` | `list[str]` tên nhóm theo `GROUPS` | Dòng thuộc nhiều nhóm trả đủ theo thứ tự; dòng không thuộc nhóm nào trả `[]` |
| `missing_groups` | `cases`: `list[case]` | `list[str]` nhóm chưa xuất hiện | Bảng rỗng trả toàn bộ `GROUPS` |
| `first_kill` | `cases`, `func` | `int` (1-based) dòng đầu tiên sai hoặc `None` | Truyền bản sao `list(stock)` chống đột biến; bắt mọi `Exception` xem như bắt được lỗi |
| `table_report` | `cases`, `reference`, `buggy` | `list[str]` các dòng báo cáo | Nếu `reference` sai ở dòng `k`, dòng đầu báo `sai ở dòng k` |

## 2. Bốn bản lỗi

| Bản lỗi | Dòng lệnh sai | Nhóm biên | Dữ liệu nhỏ nhất làm lộ lỗi | Kết quả sai / kết quả đúng |
|---|---|---|---|---|
| 1 | `if quantity <= threshold` | Biên ngưỡng (`== threshold`) | `([("A", 5)], 5)` | `["A"]` / `[]` |
| 2 | `return [code for ...]` (không `sorted`) | Chưa xếp / đảo ngược | `([("B", 1), ("A", 1)], 5)` | `["B", "A"]` / `["A", "B"]` |
| 3 | `min(quantity for code, quantity in stock)` | Rỗng | `([], 5)` | `ValueError` / `[]` |
| 4 | `if 0 < quantity < threshold` | Tồn bằng 0 | `([("A", 0)], 5)` | `[]` / `["A"]` |

## 3. Thiết kế bảng CASES

| Dòng | stock, threshold | Kết quả mong đợi (tính tay) | Nhóm biên | Bắt bản lỗi |
|---|---|---|---|---|
| 1 | `([], 5)` | `[]` | rỗng | 3 |
| 2 | `([("A", 9)], 5)` | `[]` | một phần tử, không tồn tại | — |
| 3 | `([("B", 1), ("A", 1)], 5)` | `["A", "B"]` | có trùng, đã xếp hoặc đảo ngược | 2 |
| 4 | `([("A", 5)], 5)` | `[]` | một phần tử, không tồn tại | 1 |
| 5 | `([("A", 0), ("B", 6)], 5)` | `["A"]` | đã xếp hoặc đảo ngược | 4 |

## 4. Giải thuật first_kill và lưu đồ

- **B1:** Duyệt `index, ((stock, threshold), expected)` trong `enumerate(cases, start=1)`.
- **B2:** Tạo bản sao `stock_copy = list(stock)` để bảo vệ bảng test khỏi hàm làm đột biến.
- **B3:** Gọi `func(stock_copy, threshold)` trong khối `try/except Exception`; nếu ném lỗi thì trả `index`.
- **B4:** Nếu `result != expected`, trả `index`. Hết bảng trả `None`.

```text
[Bắt đầu] -> còn dòng (index, case)?
                |-- Không --> trả None -> [Kết thúc]
                |-- Có
                     v
              stock_copy = list(stock)
              gọi func(stock_copy, threshold)
              |-- Exception --------> trả index
              |-- result != expected -> trả index
              |-- khớp ------------> quay lại B1