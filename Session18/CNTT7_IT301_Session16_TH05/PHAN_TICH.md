# Phân tích và thiết kế: xếp sản phẩm Điện Máy Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả khi hợp lệ | Thông báo khi dữ liệu sai |
|---|---|---|---|
| Xem sản phẩm theo giá | Chọn thuật toán 1, 2 hoặc 3 | Danh sách tăng dần theo giá và số phép so sánh | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 3. |
| Thêm sản phẩm | Mã, tên, giá dạng chữ | Thêm sản phẩm vào danh sách, in mã sản phẩm | In `Lỗi:` và nội dung lỗi về mã, tên hoặc giá |
| Đo thời gian | Không cần nhập | Thời gian của ba thuật toán trên 2000 sản phẩm (ms) | — |
| Thoát | Chọn 4 | In lời chào tạm biệt và kết thúc | — |

Quy tắc thêm sản phẩm: mã có dạng `DMX` và ba chữ số, mã không được trùng, tên không được rỗng, giá là số nguyên từ 10 đến 100000.

## 2. Luồng chương trình

1. Tạo danh sách năm sản phẩm mẫu.
2. In menu chính và nhận lựa chọn.
3. Nếu chọn xem sản phẩm, in menu phụ, sắp xếp bản sao danh sách bằng thuật toán đã chọn rồi in kết quả và số phép so sánh.
4. Nếu chọn thêm sản phẩm, nhận mã, tên, giá; kiểm tra dữ liệu rồi thêm sản phẩm hoặc in lỗi.
5. Nếu chọn đo thời gian, tạo dữ liệu ngẫu nhiên và đo từng thuật toán.
6. Nếu chọn thoát, in `Tạm biệt!` và dừng vòng lặp. Lựa chọn sai sẽ in thông báo và quay lại menu.

## 3. Chạy tay ba thuật toán trên 5 sản phẩm

| Thuật toán | Mã sản phẩm theo giá tăng dần | Số phép so sánh |
|---|---|---:|
| Selection sort | DMX101, DMX102, DMX107, DMX104, DMX110 | 10 |
| Bubble sort | DMX101, DMX102, DMX107, DMX104, DMX110 | 9 |
| Insertion sort | DMX101, DMX102, DMX107, DMX104, DMX110 | 7 |

## 4. Bảng số đo trên máy

Chương trình đo trực tiếp bằng `bench([2000])`; thời gian có thể khác nhau theo máy và mỗi lần chạy.

| n | selection (ms) | bubble (ms) | insertion (ms) |
|---:|---:|---:|---:|
| 2000 | Xem kết quả khi chạy chương trình | Xem kết quả khi chạy chương trình | Xem kết quả khi chạy chương trình |

Phiên bản Python, máy đo: ghi phiên bản Python và cấu hình máy đang sử dụng nếu cần lưu báo cáo.

## 5. Nhận xét

Selection sort luôn so sánh số lần cố định theo kích thước danh sách. Bubble sort có thể dừng sớm khi danh sách đã có thứ tự. Insertion sort cũng nhanh khi dữ liệu gần đúng thứ tự, nhưng với dữ liệu ngẫu nhiên số phép dịch chuyển thường tăng nhanh khi số sản phẩm tăng.
