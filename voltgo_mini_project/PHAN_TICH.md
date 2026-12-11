# PHÂN TÍCH VÀ THIẾT KẾ – MINI PROJECT VOLTGO STATION

- **Họ tên:** (em tự điền)
- **Lớp:** (em tự điền)
- **Link repository:** (em tự điền sau khi tạo repository)
- **Máy đo (CPU, hệ điều hành) và phiên bản Python:** Python 3.14; em tự bổ sung CPU và hệ điều hành trên máy của mình.

## 1. Lựa chọn cấu trúc dữ liệu

| Chức năng | Cấu trúc đã chọn | Thao tác chính và Big-O | Lý do chọn | Phương án đã loại và vì sao |
|---|---|---|---|---|
| Hàng xe chờ (FR-01, FR-05) | LinkedQueue bằng Node, giữ head, tail, size | Thêm/lấy O(1); tìm O(n) | Thêm cuối và lấy đầu nhanh, không phải dịch phần tử | List xóa đầu O(n); deque không luyện node liên kết |
| Gọi xe luân phiên ưu tiên/thường (FR-06) | Hai LinkedQueue và biến đếm | Mỗi lần gọi O(1) | Mỗi hàng giữ thứ tự đến; biến đếm nhường xe thường sau 3 lượt | Một hàng khó xử lý hai mức ưu tiên |
| Xe rời hàng chờ (FR-07) | Tìm rồi xóa trong hai LinkedQueue | O(n) | Xóa node giữa mà vẫn giữ thứ tự xe còn lại | Mảng phải dịch các phần tử sau vị trí xóa |
| Lịch sạc có Hoàn tác, Làm lại (FR-03) | List lịch và hai LinkedStack lịch sử | Stack O(1), sửa list O(n) | Stack xử lý thao tác gần nhất trước, phù hợp undo/redo | Một stack không giữ được hai chiều |
| Danh sách 5 xe vừa gọi (FR-06) | deque giới hạn 5 phần tử | Thêm cuối O(1) | Tự bỏ xe cũ nhất khi đủ 5 xe | List cần tự kiểm tra rồi xóa đầu |
| Tính tiền theo bậc (FR-08) | Đệ quy qua bảng giá | O(k), k là số bậc | Mỗi lần gọi xử lý lượng điện thuộc một bậc giá | Đề bài yêu cầu dùng đệ quy |

## 2. Độ phức tạp các phương thức

| Phương thức | Big-O (xấu nhất) | Lý do (một câu) |
|---|---|---|
| LinkedQueue.enqueue | O(1) | Nối node mới bằng tail, không duyệt hàng. |
| LinkedQueue.dequeue | O(1) | Bỏ head và cập nhật tail nếu hàng trở thành rỗng. |
| LinkedQueue.roi_hang | O(n) | Có thể phải duyệt hết hàng để tìm hoặc kết luận không có. |
| LichSac.huy_lich | O(n) | Tìm biển số và xóa khỏi list cần quét/dịch phần tử. |
| LichSac.hoan_tac (thao tác huỷ) | O(n) | Lấy từ stack O(1), nhưng chèn lại vào list có thể dịch n phần tử. |
| TramSac.xe_den | O(n) | Kiểm tra biển số trùng bằng cách duyệt các hàng. |
| TramSac.goi_xe | O(1) | Lấy đầu hàng và thêm vào deque gần đây. |

## 3. Số đo hiệu năng (chức năng 10 trên máy của bạn)

```text
n | list (ms) | LinkedQueue (ms) | deque (ms)
100 | 0.0 | 0.0 | 0.0
500 | 0.0 | 0.1 | 0.0
1000 | 0.1 | 0.1 | 0.0
2000 | 0.2 | 0.3 | 0.1

```

Nhận xét: khi n gấp đôi, thời gian mỗi cột tăng khoảng mấy lần? Vì sao? Kết luận nên dùng cách nào cho VoltGo.

Số đo rất nhỏ nên làm tròn một chữ số thập phân khiến vài kết quả thành 0.0 ms; thời gian còn tùy máy và tiến trình đang chạy. Khi n tăng từ 1000 lên 2000, list tăng từ khoảng 0.1 lên 0.2 ms, còn các kết quả LinkedQueue và deque cũng rất nhỏ nên khó so sánh chính xác bằng một lần đo. Về lý thuyết, xóa đầu list phải dịch phần tử nên tăng nhanh hơn, còn dequeue và popleft là O(1) mỗi lượt. LinkedQueue phù hợp để luyện danh sách liên kết; deque phù hợp hơn khi cần một hàng đợi thực tế, nhanh.

## 4. Phân tích mã do AI sinh (ai_thong_ke.py)

| Hàm | Đúng/Sai với yêu cầu | Big-O | Giải thích |
|---|---|---|---|
| ai_tong_kwh | Đúng | O(n) | Duyệt mỗi phiên một lần để cộng kWh. |
| ai_bo_phien_xong | Sai | O(n²) xấu nhất | Xóa khỏi list đang duyệt làm bỏ qua phần tử kế tiếp và sửa dữ liệu đầu vào; bản bo_phien_xong tạo list mới trong một lượt nên O(n). |
| ai_dem_luot | Đúng kết quả | O(n²) | Giữ thứ tự xuất hiện đầu tiên nhưng mỗi biển số lại dò kết quả và đếm toàn bộ danh sách. |
