# Phân tích lỗi: gộp danh sách phát được chia sẻ

## 1. Hình vẽ hai danh sách sau lệnh `target.tail.next = source.head`

Ban đầu:
- `mine` (`target`): `ZM001 -> ZM002 -> ZM003_a (mine.tail) -> None`
- `shared` (`source`): `ZM003_b (shared.head) -> ZM004 -> ZM005 -> None`

Sau lệnh `mine.tail.next = shared.head`:

```text
mine.head
   │
   ▼
[ZM001] ──► [ZM002] ──► [ZM003_a] (mine.tail)
                              │
                              ▼
shared.head ──► [ZM003_b] ──► [ZM004] ──► [ZM005] ──► None
                                             ▲
                                        shared.tail
Các node ZM003 (thứ hai — ZM003_b), ZM004, và ZM005 ban đầu thuộc về shared, nhưng sau lệnh nối chúng nằm trên đường đi next tính từ mine.head nên bị dùng chung cho cả hai danh sách mine và shared.

2. Vì sao ZM006 xuất hiện trong danh sách của tôi?
Khi gọi shared.add_last("ZM006"), shared tạo node mới chứa "ZM006", nối vào shared.tail.next (ZM005.next) và cập nhật shared.tail thành "ZM006".

Vì chuỗi next của mine đã nối xuyên qua ZM003_b -> ZM004 -> ZM005, nên khi gọi mine.to_text() duyệt từ mine.head theo next, vòng lặp sẽ đi qua ZM005 sang ZM006 và hiển thị thêm bài mà người nghe không tự thêm.

3. mine.tail trỏ tới đâu sau lệnh nối? Gọi mine.add_last("ZM007") thì hai danh sách ra sao?
Sau lệnh nối, mine.tail không được cập nhật nên vẫn trỏ tới node ZM003 thứ nhất (ZM003_a) (node cuối cũ của mine).

Khi gọi mine.add_last("ZM007"):

add_last gắn node "ZM007" vào sau mine.tail (ZM003_a.next = Node("ZM007")) và dời mine.tail sang "ZM007".

Danh sách của tôi (mine): thành ZM001 -> ZM002 -> ZM003 -> ZM007 -> None; các node ZM003_b, ZM004, ZM005 (và ZM006 nếu đã có) bị rớt khỏi chuỗi next của mine.

Danh sách của bạn (shared): vẫn giữ nguyên chuỗi xuất phát từ shared.head (ZM003 -> ZM004 -> ZM005 -> ... -> None) vì shared.head và shared.tail không bị đổi.

4. Cách đưa từng bài của source vào target để hai danh sách độc lập
Duyệt từng node current từ source.head đến None, nếu bài chưa có trong target thì gọi target.add_last(current.value).

target.add_last(value) tự cấp phát một Node mới riêng cho target, tự nối vào cuối, tự cập nhật head, tail và tăng size, giúp hai danh sách độc lập hoàn toàn và giữ nguyên source.

5. Cách kiểm tra bài đã có; khi nào tăng biến đếm
Dùng target.find(current.value) (trả về vị trí 0, 1, 2, ... nếu đã có, hoặc None nếu chưa có) và kiểm tra điều kiện target.find(current.value) is None (không dùng not target.find(...) vì vị trí 0 là falsy trong Python).

Chỉ tăng biến đếm số bài đã thêm khi bài chưa có trong target và đã gọi target.add_last(current.value) thành công.

6. Vì sao target rỗng báo AttributeError? Cách mới có cần xử lý riêng không?
Khi target rỗng (new_list = Playlist()), target.tail là None. Lệnh target.tail.next = source.head truy cập .next trên None nên báo AttributeError: 'NoneType' object has no attribute 'next'.

Cách mới dùng target.add_last(current.value) không cần nhánh xử lý riêng cho target rỗng, vì add_last đã tự xử lý trường hợp self.head is None.

7. Chi phí của cách làm đúng theo 
𝑛
n và 
𝑚
m; phần tốn nhất
Với 
𝑛
n là số bài của target và 
𝑚
m là số bài của source: mỗi trong 
𝑚
m bài của source gọi target.find(current.value) (tốn tối đa 
𝑂
(
𝑛
+
𝑚
)
O(n+m) bước duyệt trên target) và target.add_last(...) (tốn 
𝑂
(
1
)
O(1)).

Tổng độ phức tạp thời gian: 
𝑂
(
𝑚
⋅
(
𝑛
+
𝑚
)
)
O(m⋅(n+m)) (tương đương 
𝑂
(
𝑚
⋅
𝑛
)
O(m⋅n) khi 
𝑚
≪
𝑛
m≪n, hoặc 
𝑂
(
𝑚
2
)
O(m 
2
 ) khi target rỗng ban đầu và không trùng).

Phần tốn nhất: Vòng lặp gọi target.find(...) cho từng bài của source do phải duyệt tuyến tính qua các node của target.

8. Khi nào nối thẳng hai danh sách là chấp nhận được?
Chỉ chấp nhận được khi đây là thao tác chuyển/gộp toàn bộ danh sách nguồn và không dùng lại source như danh sách độc lập nữa, thỏa mãn các điều kiện:

target không rỗng (target.tail is not None).

source không rỗng (source.head is not None) và không trùng phần tử với target (nếu cấm trùng).

Cập nhật target.tail = source.tail, target.size += source.size, và đặt lại source về rỗng (source.head = None, source.tail = None, source.size = 0) để không dùng chung node gây đổi dữ liệu chéo.