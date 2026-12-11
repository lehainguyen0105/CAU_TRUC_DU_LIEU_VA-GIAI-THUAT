# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | ChatGPT | Link chia sẻ: (em tự thêm nếu giảng viên yêu cầu) | Hỗ trợ Phần 2: trạm sạc, tính tiền, đo hiệu năng, menu và phân tích hàm AI. |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | Giữ | `[{"kwh": 2}, {"kwh": 3}]` cho kết quả 5 | Duyệt từng phiên và cộng một lần, đúng yêu cầu, O(n). |
| ai_bo_phien_xong | Không dùng hàm lỗi; không sửa hàm gốc theo yêu cầu đề | Hai phiên xong liên tiếp ở đầu danh sách làm vòng lặp xóa bỏ qua phiên thứ hai | Hàm sửa danh sách trong lúc duyệt nên có thể bỏ sót; bản `bo_phien_xong` tạo list mới và giữ thứ tự. |
| ai_dem_luot | Giữ | `['A', 'B', 'A']` cho `[('A', 2), ('B', 1)]` | Kết quả đúng và giữ thứ tự xuất hiện đầu tiên, dù độ phức tạp O(n²). |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

Hàm `ai_bo_phien_xong` do AI viết dùng `remove` ngay trong vòng `for`. Với dữ liệu `[xong, xong, dang_sac]`, sau khi xóa phiên đầu, phiên `xong` kế tiếp bị bỏ qua vì các phần tử đổi vị trí. Em kiểm tra bằng cách gọi hàm và so sánh cả kết quả lẫn danh sách đầu vào. Em viết `bo_phien_xong` mới: duyệt danh sách một lần, thêm phiên chưa xong vào list kết quả riêng, nên không làm đổi dữ liệu ban đầu và chạy O(n).
