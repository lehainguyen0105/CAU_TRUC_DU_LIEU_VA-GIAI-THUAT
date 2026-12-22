# Phân tích và thiết kế: hợp nhất nhật ký giao dịch vé

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `merge_logs` | `log_a`, `log_b`: `list` các `tuple` `(thoi_diem, ma_gd, loai, ma_ve)` đã xếp theo `thoi_diem` (`str` `"HH:MM:SS"`), có thể rỗng | `(merged, dropped)`: `list[tuple]` đã trộn và bỏ trùng, `int` số bản ghi bị bỏ | Bẫy 1 (trùng): giữ bản đầu, tăng `dropped`; Bẫy 2 (cùng giờ, khác mã GD): `log_a` trước `log_b`; Bẫy 3 (rỗng/hết sớm): phần dư vẫn qua bỏ trùng, `([], [])` trả `([], 0)`; Bẫy 5: không đổi `log_a`, `log_b` |
| `valid_tickets` | `log`: `list[tuple]` đã hợp nhất | `(active_tickets, warnings)`: `list[str]` mã vé còn hiệu lực theo thứ tự bán, `list[str]` cảnh báo | Bẫy 4 (bán lại vé đang hiệu lực, hủy vé chưa bán, loại giao dịch lạ): không đổi danh sách vé hiệu lực, thêm cảnh báo đúng định dạng |
| `report` | `log_a`, `log_b`: hai `list[tuple]` nhật ký từ máy chủ A và B | `list[str]`: dòng tổng `Giao dịch: <t> \| Bỏ trùng: <d> \| Vé còn hiệu lực: <v>` kèm các dòng `Cảnh báo <nội dung>` | Rỗng `([], [])` trả `['Giao dịch: 0 \| Bỏ trùng: 0 \| Vé còn hiệu lực: 0']`; bất thường/trùng phản ánh đúng vào tổng và cảnh báo |

## 2. Giải thuật merge_logs, cách bỏ trùng và lưu đồ

- **B1 (Khởi tạo):** `merged = []`, `seen_tx = set()`, `dropped = 0`, `i = 0`, `j = 0`.
- **B2 (So và chọn đầu):** Khi `i < len(log_a)` và `j < len(log_b)`, nếu `log_a[i][0] <= log_b[j][0]` lấy `log_a[i]` và tăng `i`; ngược lại lấy `log_b[j]` và tăng `j`.
- **B3 (Bỏ trùng toàn cục):** Kiểm tra `ma_gd` trong `seen_tx`; nếu đã có thì `dropped += 1` và bỏ qua, nếu chưa thì thêm vào `seen_tx` và nối vào `merged`.
- **B4 (Vét phần dư):** Khi một máy chủ hết trước, duyệt nốt phần còn lại của máy chủ kia bằng chỉ số và vẫn chạy qua B3.
- **B5 (Kết thúc):** Trả về `(merged, dropped)`.

- **Cách bỏ trùng và lý do không chỉ so phần tử vừa lấy:** Dùng `seen_tx` (`set`) để đối chiếu mã giao dịch trên toàn bộ nhật ký đã hợp nhất trong $O(1)$ trung bình. Không thể chỉ so với bản ghi đứng ngay trước `merged[-1]` vì bản trùng có thể xuất hiện muộn hơn ở phía kia (lệch nhịp đồng bộ), hoặc hai bản ghi liền kề có thể khác mã giao dịch (ví dụ `G02` và `G03` cùng `07:00:09`).

```text
[Bắt đầu] -> i=0, j=0, seen_tx=set(), dropped=0
      |
      v
[i < len(log_a) và j < len(log_b)?] --Không--> [Vét dư log_a, log_b (qua B3)] -> [Trả merged, dropped]
      | Có
[log_a[i][0] <= log_b[j][0]?] --Có--> lấy log_a[i], i+=1 --\
      | Không                                                +--> [ma_gd in seen_tx?] --Có--> dropped+=1
      +--> lấy log_b[j], j+=1 -------------------------------/             | Không
                                                                           v
                                                             seen_tx.add, merged.append
3. Chạy tay merge_logs
i	j	Bản ghi lấy	Giữ / bỏ
0	0	A: ("07:00:05", "G01", "bán", "V101")	Giữ (dropped = 0)
1	0	B: ("07:00:05", "G01", "bán", "V101")	Bỏ (dropped = 1)
1	1	A: ("07:00:09", "G02", "bán", "V102")	Giữ (dropped = 1)
2	1	B: ("07:00:09", "G03", "bán", "V103")	Giữ (dropped = 1)
2	2	A: ("07:02:00", "G04", "hủy", "V101")	Giữ (dropped = 1)
3	2	B: ("07:02:00", "G04", "hủy", "V101")	Bỏ (dropped = 2)
3	3	B: ("07:03:10", "G05", "bán", "V102")	Giữ (dropped = 2)
3	4	A: ("07:05:30", "G06", "hủy", "V109")	Giữ (dropped = 2)
4	4	B: ("07:07:00", "G07", "đổi", "V103")	Giữ (dropped = 2)
4. Bộ dữ liệu thử
Đầu vào	Kết quả mong đợi	Kết quả chạy thật
Kịch bản mẫu A, B (G01–G07)	merged mã G01..G07, dropped = 2, vé ["V102", "V103"], 3 cảnh báo	Khớp (Giao dịch: 7 | Bỏ trùng: 2 | Vé còn hiệu lực: 2)
([], []) (Bẫy 3)	([], 0) / ["Giao dịch: 0 | Bỏ trùng: 0 | Vé còn hiệu lực: 0"]	Khớp
([], B[:2]) (Bẫy 3)	B[:2], dropped = 0	Khớp
Cùng giờ khác GD (G02 ở A, G03 ở B cùng 07:00:09) (Bẫy 2)	G02 đứng trước G03	Khớp
Bán lại V102, hủy V109, loại đổi (Bẫy 4)	Giữ ["V102", "V103"], đủ 3 cảnh báo	Khớp
Sao chép a, b = list(A), list(B) & 100.000 bản ghi (Bẫy 5)	a == A, b == B, len(merged) + dropped == len(a) + len(b), < 2s	Khớp
5. Độ phức tạp
merge_logs: Thời gian 
𝑂
(
𝑛
+
𝑚
)
O(n+m), bộ nhớ phụ 
𝑂
(
𝑛
+
𝑚
)
O(n+m) (cho merged và seen_tx), với 
𝑛
=
len
(
𝑙
𝑜
𝑔
_
𝑎
)
n=len(log_a), 
𝑚
=
len
(
𝑙
𝑜
𝑔
_
𝑏
)
m=len(log_b). Nhanh hơn cách nối hai nhật ký rồi gọi sorted() vốn tốn 
𝑂
(
(
𝑛
+
𝑚
)
log
⁡
(
𝑛
+
𝑚
)
)
O((n+m)log(n+m)), đáp ứng mốc xử lý lớn trong < 2s.

valid_tickets: Duyệt một lượt 
𝑂
(
𝑡
)
O(t) với active_set tra cứu/thêm/xóa 
𝑂
(
1
)
O(1) trung bình; active_tickets.remove(ticket_code) ở lệnh hủy tốn 
𝑂
(
𝑘
)
O(k) theo số vé đang hiệu lực 
𝑘
k (xấu nhất 
𝑂
(
𝑡
2
)
O(t 
2
 )). Có thể dùng dict lưu vé hiệu lực theo thứ tự chèn (Python 3.7+) nếu cần xóa 
𝑂
(
1
)
O(1).