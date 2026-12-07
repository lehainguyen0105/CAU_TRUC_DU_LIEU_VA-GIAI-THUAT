# Phân tích và thiết kế: sắp xếp lại danh sách phát

## 1. Input / Output

Quy ước chuẩn hóa đầu vào:
- Mã bài (`code`, `after_code`): `str`, xóa khoảng trắng hai đầu và chuyển chữ hoa (`code.strip().upper()`).
- Tên bài (`title`): `str`, xóa khoảng trắng hai đầu (`title.strip()`).
- Chuỗi hiển thị của mỗi node: `"<MÃ_BÀI> - <TÊN_BÀI>"`.

| Chức năng | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `add_song(code, title)` | `code: str`, `title: str` | `Đã thêm: <MÃ_BÀI> - <TÊN_BÀI>` | Trùng mã đã có: `Bài <MÃ_BÀI> đã có trong danh sách phát.` |
| `insert_after(after_code, code, title)` | `after_code: str`, `code: str`, `title: str` | `Đã chèn: <MÃ_BÀI> - <TÊN_BÀI> (sau <MÃ_MỐC>)` | - **Bẫy 1 (trùng mã chèn — kiểm tra trước khi tìm mốc):** `Bài <MÃ_BÀI> đã có trong danh sách phát.`<br>- **Bẫy 2 (không có bài mốc hoặc danh sách trống):** `Không tìm thấy bài <MÃ_MỐC> để chèn sau.`<br>- **Bẫy 3 (chèn sau node cuối rồi `add_song` tiếp):** Cập nhật `tail` sang node mới chèn nên `add_song` sau nối đúng vào cuối mới. |
| `move_to_top(code)` | `code: str` | `Đã đưa lên đầu: <MÃ_BÀI> - <TÊN_BÀI>` | - **Bẫy 4 (đưa node cuối lên đầu rồi `add_song`):** Khi gỡ node cuối, `tail` lùi về node trước đó và đặt `next = None` nên `add_song` sau không làm mất bài.<br>- **Bẫy 5a (bài đã ở đầu, kể cả danh sách 1 phần tử):** `Bài <MÃ_BÀI> đã ở đầu danh sách phát.`<br>- **Bẫy 5b (không tìm thấy mã hoặc danh sách trống):** `Không tìm thấy bài <MÃ_BÀI> trong danh sách phát.` |
| `to_lines()` | Không có tham số (`self`) | `list[str]` gồm các dòng đánh số từ `1`: `"1. <MÃ_BÀI> - <TÊN_BÀI>"`, ... | Danh sách trống: `["Danh sách phát đang trống."]` |

## 2. Giải pháp

### insert_after: thứ tự gán hai liên kết, hình vẽ khi gán ngược thứ tự

Khi chèn `new_node` vào ngay sau `anchor`, phải gán **liên kết của `new_node` trước**, rồi mới gán **liên kết của `anchor` sau** (nếu `anchor` là `tail` cũ thì cập nhật `self.tail = new_node`):
1. `new_node.next = anchor.next`
2. `anchor.next = new_node`

Nếu gán ngược thứ tự (`anchor.next = new_node` trước):

```text
Trước khi chèn:
[anchor] ──► [B] ──► [C] ──► None

Bước sai 1: anchor.next = new_node
[anchor] ──► [new_node]    [B] ──► [C] ──► None
                                ▲
            mất đường trỏ trực tiếp tới [B] nếu chưa giữ tham chiếu

Bước sai 2: new_node.next = anchor.next  -->  new_node.next tự trỏ vào chính new_node
[anchor] ──► [new_node] ◄──┐
               └────────────┘     (tạo vòng lặp vô hạn, [B] và [C] bị rơi khỏi danh sách)
move_to_top: node cần giữ khi duyệt, hình vẽ hai trường hợp (bài ở giữa, bài ở cuối)Trong danh sách liên kết đơn, để gỡ một node không phải head, khi duyệt cần giữ đồng thời prev (node ngay trước node cần đưa lên đầu) và curr (node cần đưa lên đầu), vì ta cần prev.next để nối bỏ qua curr.Trường hợp 1: Bài cần đưa lên nằm ở giữa (prev tồn tại, curr không phải tail)PlaintextTrước:
[head] ──► ... ──► [prev] ──► [curr] ──► [after] ──► ... ──► [tail]

Sau khi sửa liên kết:
1. prev.next = curr.next
2. curr.next = head_cũ
3. head = curr

[head == curr] ──► [head_cũ] ──► ... ──► [prev] ──► [after] ──► ... ──► [tail]
Trường hợp 2: Bài cần đưa lên nằm ở cuối (curr is tail, prev tồn tại)PlaintextTrước:
[head] ──► ... ──► [prev] ──► [curr == tail] ──► None

Sau khi sửa liên kết:
1. prev.next = None
2. tail = prev
3. curr.next = head_cũ
4. head = curr

[head == curr] ──► [head_cũ] ──► ... ──► [prev == tail] ──► None
3. Mã giảinsert_afterPlaintextHAM insert_after(after_code, code, title):
    norm_code  <- code.strip().upper()
    norm_after <- after_code.strip().upper()
    norm_title <- title.strip()

    # Bẫy 1: kiểm tra trùng mã trước khi tìm bài mốc
    NEU tim_thay_ma(norm_code) != None:
        TRA VE "Bài " + norm_code + " đã có trong danh sách phát."

    anchor <- tim_node_theo_ma(norm_after)
    # Bẫy 2: không tìm thấy bài mốc hoặc danh sách trống
    NEU anchor == None:
        TRA VE "Không tìm thấy bài " + norm_after + " để chèn sau."

    new_node <- Node(norm_code + " - " + norm_title)
    new_node.next <- anchor.next
    anchor.next   <- new_node

    NEU anchor == self.tail:
        self.tail <- new_node

    self.size <- self.size + 1
    TRA VE "Đã chèn: " + new_node.value + " (sau " + norm_after + ")"
KET THUC HAM
move_to_topPlaintextHAM move_to_top(code):
    norm_code <- code.strip().upper()

    NEU self.head == None:
        TRA VE "Không tìm thấy bài " + norm_code + " trong danh sách phát."

    NEU ma_cua(self.head) == norm_code:
        TRA VE "Bài " + norm_code + " đã ở đầu danh sách phát."

    prev <- self.head
    curr <- self.head.next
    KHI curr != None VA ma_cua(curr) != norm_code:
        prev <- curr
        curr <- curr.next
    KET THUC KHI

    NEU curr == None:
        TRA VE "Không tìm thấy bài " + norm_code + " trong danh sách phát."

    NEU curr == self.tail:
        self.tail <- prev

    prev.next <- curr.next
    curr.next <- self.head
    self.head <- curr

    TRA VE "Đã đưa lên đầu: " + curr.value
KET THUC HAM
4. Big-O thời gian (n là số bài)Chức năngBig-OLý doadd_song$O(n)$Kiểm tra trùng mã bằng cách duyệt từ đầu danh sách tốn $O(n)$; thao tác nối node mới vào self.tail và cập nhật self.size tốn $O(1)$.insert_after$O(n)$Duyệt kiểm tra trùng và duyệt tìm node mốc tối đa $O(n)$ bước; thao tác gán liên kết và cập nhật self.tail tốn $O(1)$.move_to_top$O(n)$Tìm node cần chuyển tốn tối đa $O(n)$ bước; gỡ node và nối lên đầu danh sách tốn $O(1)$.to_lines$O(n)$Phải duyệt qua toàn bộ $n$ node để tạo danh sách dòng có đánh số thứ tự.Trong move_to_top: phần tìm tốn $O(n)$, phần gỡ và nối tốn $O(1)$.So với list Python: Trên list Python, khi đã biết vị trí, thao tác chèn vào giữa (insert) hoặc gỡ/xóa ở đầu/giữa (pop) phải dịch chuyển các phần tử liền kề nên tốn $O(n)$ cho bước dịch chuyển, đồng thời truy cập theo chỉ số tốn $O(1)$. Ngược lại, danh sách liên kết đơn có head/tail khi đã đứng đúng node chỉ sửa con trỏ trong $O(1)$ (không dịch chuyển phần tử), nhưng muốn tìm vị trí theo mã bài vẫn phải duyệt tuần tự $O(n)$.