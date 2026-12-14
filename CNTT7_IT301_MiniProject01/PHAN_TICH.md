# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** Lê Hải Nguyên
- **Lớp:** CNTT7

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | Hai `LinkedQueue` (`hang_uu_tien`, `hang_thuong`) cài bằng `Node` nối nhau | `enqueue` $O(1)$, `dequeue` $O(1)$, `size` $O(1)$ | Đảm bảo nguyên tắc vào trước ra trước (FIFO) và thêm/xóa hai đầu danh sách luôn mất hằng số thời gian $O(1)$ nhờ con trỏ `head` và `tail`. | `list` của Python bị loại vì thao tác lấy đầu `pop(0)` phải dịch chuyển toàn bộ phần tử còn lại nên tốn $O(n)$. |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai `LinkedQueue` kết hợp biến đếm `_lien_tiep` | `goi_xe` $O(1)$ | Tách riêng hai mức pin giúp quyết định gọi xe theo quy tắc tối đa 3 xe ưu tiên liên tiếp chỉ bằng vài phép so sánh và gọi `dequeue()` trong $O(1)$. | Dùng một hàng đợi duy nhất bị loại vì khi cần chèn lượt xe thường sau 3 xe ưu tiên sẽ phải duyệt hoặc dời phần tử mất $O(n)$. |
| Xe rời hàng chờ (FR-07) | `LinkedQueue.roi_hang` duyệt bằng hai con trỏ `prev`, `current` | `roi_hang` $O(n)$ | Xe có thể rời hàng ở bất kỳ vị trí nào (đầu, giữa, cuối) nên duyệt tuyến tính và nối lại liên kết `prev.next = current.next` là đơn giản và tiết kiệm bộ nhớ nhất. | Dùng `dict` hoặc `set` để tra cứu nhanh bị loại do vi phạm ràng buộc thiết kế C-03 và không giữ thứ tự hàng chờ. |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | `list` (`ds_lich`) kết hợp hai `LinkedStack` (`_lich_su`, `_lam_lai`) | `push` $O(1)$, `pop` $O(1)$, `clear` $O(1)$, `huy_lich` $O(n)$ | Thao tác đặt/hủy gần nhất luôn cần hoàn tác trước theo cơ chế LIFO, nên hai ngăn xếp `_lich_su` và `_lam_lai` xử lý Undo/Redo trực tiếp trong $O(1)$ cho thao tác ngăn xếp. | Sao chép toàn bộ danh sách `ds_lich` sau mỗi bước (snapshot) bị loại vì tốn $O(n)$ bộ nhớ và thời gian cho mỗi lần thao tác. |
| Danh sách 5 xe vừa gọi (FR-06) | `collections.deque(maxlen=5)` | `append` $O(1)$, chuyển sang `list` $O(1)$ (tối đa 5 phần tử) | `deque` với `maxlen=5` tự động đẩy phần tử cũ nhất ở đầu ra khi thêm phần tử thứ 6 ở cuối mà không cần viết thêm logic cắt danh sách. | `list` thông thường bị loại vì mỗi lần vượt quá 5 phần tử phải gọi `pop(0)` hoặc cắt lát danh sách. |
| Tính tiền theo bậc (FR-08) | Danh sách tuple `[(kWh_bậc, đơn_giá), ...]` kết hợp hàm đệ quy | `tien_sac` $O(k)$ với $k$ là số bậc giá | Số bậc giá ít (thường 3–5 bậc), đệ quy tách từng bậc ở đầu danh sách `bang_gia[0]` rồi gọi tiếp trên `bang_gia[1:]` giúp mã ngắn gọn, không dùng vòng lặp theo đúng FR-08. | Dùng vòng lặp `for`/`while` hoặc `sum()` bị loại vì đề bài FR-08 yêu cầu cài đặt hoàn toàn bằng đệ quy. |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | $O(1)$ | Nhờ lưu trực tiếp con trỏ `tail`, việc tạo node mới và gắn vào cuối hàng chỉ thực hiện số phép gán cố định mà không cần duyệt danh sách. |
| LinkedQueue.dequeue | $O(1)$ | Thao tác chỉ lấy giá trị tại `head` và dịch con trỏ `head = head.next` trong thời gian hằng số. |
| LinkedQueue.roi_hang | $O(n)$ | Trong trường hợp xấu nhất (xe nằm ở cuối hàng hoặc không có trong hàng), hàm phải duyệt qua toàn bộ $n$ node từ `head` đến `tail`. |
| LichSac.huy_lich | $O(n)$ | Hàm phải duyệt tìm biển số trong `ds_lich` và gọi `pop(vi_tri)` làm dịch chuyển các phần tử phía sau trên `list`. |
| LichSac.hoan_tac (thao tác huỷ) | $O(n)$ | Khi hoàn tác một lệnh `"huy"`, thao tác `ds_lich.insert(vi_tri, bien_so)` phải dịch phải tối đa $n$ phần tử đứng sau `vi_tri`. |
| TramSac.xe_den | $O(n)$ | Hàm phải chuyển đổi và kiểm tra trùng biển số trên toàn bộ phần tử hiện có của `hang_uu_tien` và `hang_thuong` trước khi xếp hàng. |
| TramSac.goi_xe | $O(1)$ | Hàm chỉ kiểm tra điều kiện đếm `_lien_tiep`, gọi `dequeue()` từ một trong hai `LinkedQueue` và thêm vào `gan_day` đều mất $O(1)$. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
(Chạy python main.py -> chọn 10 -> dán 4 dòng kết quả vào đây và xoá dòng này)