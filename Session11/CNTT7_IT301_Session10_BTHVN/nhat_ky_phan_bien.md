# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: Lê Hải Nguyên  Mã sinh viên: N25DTCN039

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Nhật ký đầy (`log_size=3`), thêm 4 dòng liên tiếp và kiểm tra thứ tự `list(room.log)` | `test_em_note_log_order_when_full` | Dùng `appendleft` làm ngược chiều nhật ký (mới ở trái) và đẩy sai dòng | **sửa** | Đổi `room.log.appendleft(text)` thành `room.log.append(text)` | `list(room.log)` đúng thứ tự `["DONG_2", "DONG_3", "DONG_4"]` |
| `peek_next` | Hàng chờ rỗng (`deque()`), gọi `peek_next(room)` | `test_em_peek_next_empty` | Gọi thẳng `room.waiting[0]` gây `IndexError` khi hàng chờ rỗng | **sửa** | Thêm `if not room.waiting: return None` trước `room.waiting[0]` | Trả `None` khi rỗng; trả phần tử đầu và giữ nguyên hàng chờ khi có khách |
| `move_all_to_backup` | Hàng chờ rỗng, hàng có phần tử, và đo tốc độ với `n = 25000, 50000, 100000` | `test_em_move_all_to_backup_empty_and_after` + `do_thoi_gian.py` | Lặp `queue.pop(0)` tốn $O(n^2)$ và dùng `list.pop(0)` trái quy định | **loại bỏ** | Bỏ vòng lặp `pop(0)`, thay bằng `moved = list(room.waiting)` rồi `room.waiting.clear()` | Trả đúng `list` theo thứ tự, làm rỗng `waiting`, chạy tuyến tính $O(n)$ |
| `waiting_position` | Hàng chờ rỗng, mã không tồn tại, và mã lặp trong hàng chờ | `test_em_waiting_position_empty_and_duplicate` | Duyệt tuyến tính $O(n)$ trên `deque` | **giữ** | Giữ logic duyệt theo thứ tự từ 1 và trả `None` nếu không thấy | Trả đúng vị trí đầu tiên (đếm từ 1) hoặc `None` nếu không có |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 40.29 | - | 6.27 | - |
| 50 000 | 147.99 | ~3.67x | 12.86 | ~2.05x |
| 100 000 | 600.79 | ~4.06x | 24.85 | ~1.93x |

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: 8 passed

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

4 test mẫu của AI chỉ kiểm tra các tình huống thuận lợi cơ bản (hàng chờ không rỗng, nhật ký chưa đầy, danh sách nhỏ) và chỉ kiểm tra sự tồn tại bằng `in room.log` thay vì kiểm tra thứ tự hoặc độ phức tạp khi dữ liệu lớn. Vì vậy các lỗi như `IndexError` khi hàng chờ rỗng, ngược thứ tự nhật ký khi đầy `maxlen`, hay chi phí $O(n^2)$ của `pop(0)` không bị phát hiện.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: Rà soát các trường hợp biên, độ phức tạp thời gian và cách đo `timeit` cho 4 hàm trong `ai_phong_thi.py` (`note`, `peek_next`, `move_all_to_backup`, `waiting_position`).
- Chỗ không đồng ý và bằng chứng: Không đồng ý với lý do AI đưa ra để dùng `appendleft` trong `note` vì làm sai quy ước `cũ ở trái, mới ở phải` của `ExamRoom.log` (chứng minh qua `test_em_note_log_order_when_full`), và không dùng cách lặp `queue.pop(0)` trong `move_all_to_backup` vì gây chi phí $O(n^2)$ khi `n` tăng lên `25 000`, `50 000`, `100 000`.