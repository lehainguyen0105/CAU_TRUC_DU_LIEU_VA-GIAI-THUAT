# Phân tích và thiết kế: tài khoản cảnh báo VietinBank

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả |
|---|---|---|
| Kiểm tra giao dịch | Số tài khoản và số tiền | Báo chặn nếu tài khoản có trong danh sách; nếu không thì cho phép chuyển |
| Thêm tài khoản cảnh báo | Một số tài khoản | Thêm vào set và báo số lượng tài khoản hiện có |
| Kiểm tra một lô | Các số tài khoản cách nhau bằng dấu phẩy | Số tài khoản bị chặn, tổng số tài khoản và danh sách bị chặn |
| Đo list và set | Không cần nhập | Thời gian tra cứu với các kích thước dữ liệu khác nhau |

Số tài khoản được bỏ dấu cách và dấu gạch trước khi kiểm tra. Sau khi chuẩn hóa, số phải có từ 9 đến 14 chữ số. Số tiền phải là số nguyên từ 10.000 trở lên.

## 2. Luồng chương trình

1. Tạo danh sách cảnh báo mẫu và chuyển thành `set` để tra cứu.
2. Hiện menu trong vòng lặp, nhận lựa chọn từ 1 đến 5.
3. Thực hiện chức năng được chọn; dữ liệu sai được bắt bằng `try/except` và in ra thông báo lỗi.
4. Khi chọn 5, in lời chào tạm biệt và kết thúc vòng lặp.

## 3. Số đo trên máy

Chạy chức năng 4 để đo trên máy đang sử dụng. Chương trình tạo dữ liệu trước khi bấm giờ; mỗi lần tra cứu tìm phần tử cuối danh sách để thể hiện rõ chi phí duyệt list.

| n | list (ms) | set (ms) | Tỉ lệ khi n gấp đôi |
|---:|---:|---:|---:|
| 10.000 | Xem kết quả chạy | Xem kết quả chạy | — |
| 20.000 | Xem kết quả chạy | Xem kết quả chạy | — |
| 40.000 | Xem kết quả chạy | Xem kết quả chạy | — |

## 4. Big-O của `in` trên list và set

- `giá_trị in list`: O(n) trong trường hợp xấu nhất vì phải lần lượt kiểm tra các phần tử.
- `giá_trị in set`: trung bình O(1), vì set dùng bảng băm để tìm phần tử. Trường hợp xấu nhất có thể là O(n) khi xảy ra nhiều va chạm.

## 5. Kết luận gửi ban quản lý

Với danh sách cảnh báo cần tra cứu nhiều lần, dùng `set` giúp kiểm tra tài khoản nhanh hơn so với duyệt `list`. Chương trình chuẩn hóa tài khoản trước khi tra cứu để các cách nhập có dấu cách hoặc dấu gạch vẫn được nhận diện đúng.
