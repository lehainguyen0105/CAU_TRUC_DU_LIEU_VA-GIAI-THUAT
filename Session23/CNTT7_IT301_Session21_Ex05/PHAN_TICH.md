# Phân tích lỗi: đối soát hai khoản đặt cọc

1. **Chạy tay (700, bản gốc):** `j=0` (900, seen=[900], need=-200, không); `j=1` (350, seen=[900,350], need=350, có → trả `(1, 1), 2`).
2. **Lỗi ghép chính nó:** `seen.append(...)` đặt trước `if need in seen:` (sai quy tắc tra trước, ghi sau). 1500/1600 không lộ lỗi vì chưa gặp trường hợp trùng/tự ghép trước khi khớp.
3. **1 vòng lặp vẫn O(n²):** `seen` là `list` nên `in` và `.index()` dò O(j) mỗi bước (~1,8 tỷ phép so với 60.000 đơn).
4. **Từ điển:** lưu `seen[amounts[j]] = j` (tiền → vị trí) để giữ chỉ số gốc.
5. **Chạy tay sau sửa (700):** dừng ở `j=4`, trả `((1, 4), 5)`.
6. **Nhiều đơn trùng 350:** tại `j=4`, `seen[350]=1`; có 3 đơn 350 vẫn trả `(1, 4)` (cặp đầu tiên).
7. **Độ phức tạp:** O(n) thời gian TB, O(n) bộ nhớ phụ. Không dùng hai con trỏ vì sort làm mất chỉ số gốc.
8. **Test:** `[], 1500` → `(None, 0)`; `[900], 1500` → `(None, 1)`; `[350,350], 700` → `((0,1), 2)`; `[900], 1800` → `(None, 1)`; `[900,350,600], 5000` → `(None, 3)`.