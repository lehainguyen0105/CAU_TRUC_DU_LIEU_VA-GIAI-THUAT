# Phân tích và thiết kế: lọc sản phẩm theo giá Nguyễn Kim

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem danh mục | Lựa chọn menu `1` (chuỗi) | Danh sách sản phẩm theo `(giá, mã)`, mỗi dòng gồm số thứ tự, mã, tên, giá; cuối danh sách in `Có n sản phẩm`. | Lựa chọn menu không thuộc `1`–`5`: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |
| Lọc trong khoảng | Menu phụ `1`; giá bắt đầu và kết thúc (chuỗi số nguyên, có thể có dấu chấm phân cách hàng nghìn) | Các sản phẩm có `giá bắt đầu <= giá <= giá kết thúc`, theo thứ tự danh mục. | Giá không hợp lệ: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. Khoảng ngược: `Lỗi: Khoảng giá không hợp lệ: <giá đầu> - <giá cuối>`. Chọn sai menu phụ: `Lỗi: Lựa chọn lọc phải từ 1 đến 4`. |
| Lọc dưới mức giá | Menu phụ `2`; giá tối đa (chuỗi) | Sản phẩm có giá **nhỏ hơn** mức nhập; giá bằng mức nhập không được lấy. | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. |
| Lọc từ mức giá trở lên | Menu phụ `3`; giá tối thiểu (chuỗi) | Sản phẩm có giá **lớn hơn hoặc bằng** mức nhập. | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. |
| Gợi ý theo ngân sách | Menu chính `3`; ngân sách (chuỗi) | In sản phẩm đắt nhất có giá không vượt ngân sách và sản phẩm rẻ nhất vượt ngân sách. Nếu không có sản phẩm phù hợp ở một phía, in `không có`. | Giá sai: `Lỗi: Giá phải là số nguyên từ 0 đến 200000000`. |
| Thêm sản phẩm | Menu chính `4`; giá (chuỗi), mã (chuỗi), tên (chuỗi) | Chuẩn hóa mã thành chữ hoa, tên thành một khoảng trắng giữa các từ; chèn sản phẩm đúng thứ tự `(giá, mã)` và in vị trí bắt đầu từ 1. | Giá sai như trên; mã sai: `Mã sản phẩm phải có dạng NK và 4 chữ số`; mã trùng: `Mã sản phẩm đã có: <mã>`; tên rỗng hoặc dài hơn 40 ký tự: `Tên sản phẩm phải có từ 1 đến 40 ký tự`. |
| Thoát | Menu chính `5` | In số sản phẩm hiện có và lời chào tạm biệt. | — |

Giá hợp lệ là số nguyên từ `0` đến `200000000`. Dấu chấm được xem là dấu phân cách hàng nghìn, ví dụ `3.990.000` được đổi thành `3990000`; dấu phẩy, số âm, chữ hoặc giá vượt giới hạn bị từ chối.

## 2. Luồng chương trình và menu phụ

1. `main()` tạo danh mục mẫu đã sắp theo `(giá, mã)` và tập mã để kiểm tra trùng.
2. Menu chính lặp cho đến khi người dùng chọn `5`:
   - `1`: in toàn bộ danh mục.
   - `2`: mở menu lọc phụ. Chọn `1` để lọc trong khoảng, `2` để lọc dưới mức, `3` để lọc từ mức trở lên, `4` để quay lại menu chính. Lựa chọn sai chỉ báo lỗi rồi tiếp tục menu phụ.
   - `3`: kiểm tra ngân sách, tìm và in hai gợi ý.
   - `4`: nhận giá, mã, tên; kiểm tra dữ liệu rồi chèn sản phẩm. Nếu dữ liệu sai, in lỗi và quay lại menu chính.
   - `5`: in số sản phẩm và kết thúc.
3. Những hàm nghiệp vụ trong `loc_gia.py` nhận/đưa giá dưới dạng số nguyên. `money()` chỉ định dạng giá để hiển thị, thêm dấu chấm hàng nghìn và ký hiệu `đ`.

## 3. Mốc tìm cho bisect; bảng vị trí trên dữ liệu mẫu

Danh mục mẫu được sắp theo `(giá, mã)`. Chỉ số trong Python bắt đầu từ `0`:

| Chỉ số | Giá | Mã |
|---:|---:|---|
| 0 | 2.490.000 | NK1007 |
| 1 | 3.990.000 | NK1002 |
| 2 | 3.990.000 | NK1005 |
| 3 | 6.490.000 | NK1001 |
| 4 | 8.990.000 | NK1004 |
| 5 | 8.990.000 | NK1008 |
| 6 | 12.990.000 | NK1003 |
| 7 | 24.990.000 | NK1006 |

`bisect_left(catalog, (mốc, ""))` trả về chỉ số đầu tiên có khóa `(giá, mã)` không nhỏ hơn mốc. Vì mã sản phẩm không rỗng, `(mốc, "")` đứng trước tất cả sản phẩm có cùng giá `mốc`. Cách này tìm được đầu nhóm giá trùng và giữ đúng thứ tự mã.

| Truy vấn | Mốc và chỉ số tìm được | Lát cắt / kết quả trên mẫu |
|---|---|---|
| `below(c, 3.990.000)` | Mốc `3.990.000`, chỉ số `1` | `c[:1]`: NK1007 |
| `at_least(c, 12.990.000)` | Mốc `12.990.000`, chỉ số `6` | `c[6:]`: NK1003, NK1006 |
| `in_range(c, 3.990.000, 8.990.000)` | Đầu: `3.990.000` → `1`; cuối loại trừ: `8.990.001` → `6` | `c[1:6]`: NK1002, NK1005, NK1001, NK1004, NK1008 |
| `suggest(c, 8.990.000)` | Mốc `8.990.001` → `6` | Sản phẩm vừa túi tiền `c[5]` = NK1008; sản phẩm tiếp theo `c[6]` = NK1003 |

## 4. Mốc “giá đến + 1”

Khoảng lọc bao gồm cả giá đầu và giá cuối. `bisect_left` dùng mốc bên phải theo kiểu nửa mở: chỉ số đầu tiên **không thuộc** kết quả. Vì giá là số nguyên, hàm tìm `high + 1`; mọi sản phẩm giá `<= high` nằm trước vị trí đó, còn giá `high + 1` (nếu có) bị loại. Sau đó lấy `catalog[left:right]`.

Ví dụ lọc đến `8.990.000`: mốc phải là `8.990.001`, vị trí là `6`, nên cả hai sản phẩm giá `8.990.000` tại chỉ số `4` và `5` đều được giữ. Nếu chỉ tìm `8.990.000`, vị trí trả về sẽ là `4`, làm mất hai sản phẩm đúng bằng giá cuối.

Ngân sách cũng cần tìm sản phẩm đầu tiên **đắt hơn** ngân sách. Do giá nguyên, `suggest()` tìm `budget + 1`; phần tử ngay trước vị trí đó là sản phẩm đắt nhất còn vừa ngân sách, phần tử tại vị trí đó là sản phẩm rẻ nhất vượt ngân sách. Các trường hợp vị trí ở đầu/cuối danh mục được xử lý bằng `None`.

## 5. Big-O

Gọi `n` là số sản phẩm và `k` là số sản phẩm được trả về.

| Thao tác | Thời gian | Bộ nhớ phụ / kết quả |
|---|---:|---:|
| `check_price` | `O(L)` với `L` là độ dài chuỗi giá | `O(L)` do tạo chuỗi đã chuẩn hóa |
| `below`, `at_least` | Tìm `O(log n)`, tạo lát cắt `O(k)` | `O(k)` cho danh sách kết quả mới |
| `in_range` | Hai lần tìm `O(log n)`, tạo lát cắt `O(k)`; tổng `O(log n + k)` | `O(k)` cho danh sách kết quả mới |
| `suggest` | `O(log n)` | `O(1)` |
| `add_product` | Tìm vị trí `O(log n)`, chèn vào list `O(n)`; tổng `O(n)` | Chèn tại chỗ; không tạo danh sách kết quả |
| In danh sách bằng `show_rows` | `O(k)` | `O(1)` ngoài dữ liệu đang in |

`bisect_left` giúp tìm ranh giới nhanh mà không duyệt toàn bộ danh mục. Việc tạo lát cắt vẫn tốn thời gian và bộ nhớ tỷ lệ với số sản phẩm được trả về; chèn vào list Python có thể phải dịch chuyển nhiều phần tử nên là `O(n)`.
