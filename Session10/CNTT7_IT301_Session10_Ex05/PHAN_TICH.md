# Phân tích lỗi: Chồng phiếu xuất kho Tiki (SlipStack)

## 1. Chuỗi nút sau 3 lần push và trạng thái head sau lần pop đầu

Sau ba lần gọi `push("PX01")`, `push("PX02")`, `push("PX03")`:

```text
head
 │
 ▼
[ "PX03" | next ] ──► [ "PX02" | next ] ──► [ "PX01" | next: None ]
(_size = 3)
Ở bản gốc chưa sửa, sau lần pop() đầu tiên, head vẫn trỏ vào nút "PX03" và _size vẫn là 3 vì hàm chưa dịch chuyển self.head và chưa giảm self._size.

Do head không chuyển sang nút "PX02", các lần pop() tiếp theo luôn trả lại "PX03", khiến "PX02" và "PX01" không bao giờ được xử lý.

2. Cách sửa pop và thứ tự các câu lệnh
Trong SlipStack.pop(), sau khi kiểm tra rỗng và đọc value = self.head.value, thêm hai dòng theo đúng thứ tự trước return value:

self.head = self.head.next

self._size -= 1

Nếu đảo thứ tự (dời self.head = self.head.next trước khi đọc self.head.value):

Khi có từ 2 phiếu trở lên, pop() trả về sai phiếu (lấy nhầm phiếu đứng sau thay vì phiếu trên cùng).

Khi chỉ còn đúng 1 phiếu, sau khi self.head thành None, đọc self.head.value sẽ báo lỗi AttributeError.

3. Nút "PX03" cũ sau khi sửa
Sau khi sửa pop(), self.head chuyển sang nút "PX02". Vì liên kết chỉ đi một chiều từ head xuống dưới, không còn biến hay nút nào tham chiếu tới nút "PX03" cũ; bộ đếm tham chiếu về 0 và Python Garbage Collector sẽ tự động thu hồi bộ nhớ của nút đó.

4. Vì sao peek trả None là sai đặc tả
Theo đặc tả, khi ngăn xếp rỗng thì cả pop() và peek() đều phải báo IndexError("ngăn xếp rỗng"). Trả None làm lẫn trạng thái rỗng với giá trị hợp lệ.

Ví dụ lỗi tại màn hình quầy: giao diện gọi slips.peek() để ghép chuỗi hoặc gọi phương thức chuỗi như f"Phiếu tiếp theo: {slips.peek()}" hoặc slips.peek().strip(). Khi rỗng, trả None có thể hiển thị nhầm "Phiếu tiếp theo: None" hoặc gây AttributeError làm đứng màn hình quầy.

5. Độ phức tạp (Big-O), vai trò của _size và so sánh ArrayStack
Thao tác / Tiêu chí	SlipStack (Linked List, đỉnh ở head)	ArrayStack (list Python, đỉnh ở cuối)
push	O(1) mọi trường hợp	Trung bình O(1), đôi khi O(n) khi cấp phát mở rộng mảng
pop	O(1)	O(1)
peek	O(1)	O(1)
size	O(1) (nhờ lưu _size)	O(1)
Bộ nhớ thêm	Thêm 1 Node cho mỗi phần tử; đúng số lượng đang có	Lưu tham chiếu trên mảng (8 byte/ô trên 64-bit); có thể dư chỗ khi mở rộng
Dùng _size thay vì duyệt đếm nút giúp size() luôn chạy O(1), tránh tốn O(n) mỗi lần màn hình quầy cập nhật số phiếu còn lại.

6. Bộ dữ liệu thử
Dữ liệu	Kết quả mong đợi	Sau khi sửa
Chồng 1 phiếu: push("PX01"), kiểm tra size(), peek(), pop()	size() == 1, peek() == "PX01", pop() == "PX01", sau đó is_empty() == True, size() == 0	Khớp hoàn toàn
pop() trên chồng rỗng: SlipStack() rồi gọi pop()	Báo IndexError("ngăn xếp rỗng")	Khớp hoàn toàn
push() sau khi pop() hết: push("PX01"), pop(), rồi push("PX02")	size() == 1, is_empty() == False, peek() == "PX02"	Khớp hoàn toàn
peek() hai lần liên tiếp: push("PX01"), push("PX02"), gọi peek() 2 lần	Cả 2 lần trả "PX02", size() giữ nguyên 2	Khớp hoàn toàn