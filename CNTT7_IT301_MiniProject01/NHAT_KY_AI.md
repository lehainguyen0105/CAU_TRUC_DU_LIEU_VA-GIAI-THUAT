# NHẬT KÝ DÙNG AI – MINI PROJECT VOLTGO STATION

## 1. Các cuộc trò chuyện với AI (Phần 2)

| STT | Công cụ | Link chia sẻ | Dùng cho mục nào |
|---|---|---|---|
| 1 | Gemini | *(điền link chia sẻ cuộc trò chuyện nếu có)* | Phần 2 (AI-1 / AI-2): `tram_sac.py`, `tien_sac.py`, `do_hieu_nang.py`, `main.py`, `ai_thong_ke.py` (`bo_phien_xong`) và nhật ký AI |

## 2. Giữ – sửa – loại bỏ (ai_thong_ke.py)

| Hàm | Quyết định (giữ / sửa / loại bỏ) | Dữ liệu thử chứng minh | Lý do |
|---|---|---|---|
| ai_tong_kwh | giữ | `[{"bien_so": "51K-123.45", "kwh": 20, "trang_thai": "xong"}, {"bien_so": "51G-999.99", "kwh": 15, "trang_thai": "dang_sac"}]` -> `35`; `[]` -> `0` | Tính đúng tổng `kwh` của mọi phiên trong `O(n)` và không làm biến đổi danh sách đầu vào. |
| ai_bo_phien_xong | loại bỏ | `ds = [{"bien_so": "51A-111.11", "kwh": 10, "trang_thai": "xong"}, {"bien_so": "51B-222.22", "kwh": 12, "trang_thai": "xong"}, {"bien_so": "51C-333.33", "kwh": 20, "trang_thai": "dang_sac"}]` | Vừa duyệt `for phien in ds_phien:` vừa gọi `ds_phien.remove(phien)` làm đột biến list gốc, bỏ sót phần tử khi xóa liên tiếp và trả về chính list đầu vào thay vì list mới; thay bằng `bo_phien_xong` chạy `O(n)`. |
| ai_dem_luot | sửa | `["51K-123.45", "51G-456.78", "51K-123.45", "51H-789.01"]` -> `[("51K-123.45", 2), ("51G-456.78", 1), ("51H-789.01", 1)]` | Đếm đúng thứ tự xuất hiện đầu tiên nhưng mỗi lần gặp biển số mới lại tạo list comprehension và gọi `.count()` nên tốn `O(n^2)` khi dữ liệu lớn; cần ghi nhận hiệu năng và tối ưu khi dùng thực tế. |

## 3. Mã AI viết cho bạn ở Phần 2: một chỗ AI viết sai hoặc chưa đủ và cách bạn phát hiện

- **Đoạn mã AI gợi ý (ban đầu ở `tram_sac.xe_den`):** chỉ ép `int(pin_text)` rồi kiểm tra `0 <= pin <= 100` mà không chặn kiểu `bool` (`isinstance(pin_text, bool)`).
- **Lỗi / thiếu sót:** trong Python, `bool` là lớp con của `int` (`True == 1`, `False == 0`), nên nếu truyền `True` hoặc `False` vào `xe_den("51K-123.45", True)` thì `int(True)` thành `1` thay vì báo lỗi `Pin phải là số nguyên từ 0 đến 100`.
- **Dữ liệu thử làm lộ lỗi / trường hợp biên đã kiểm chứng:**
  - `xe_den("51K-123.45", True)` và `xe_den("51K-123.45", False)` (lỗi kiểu `bool`).
  - `xe_den(" 51k-123.45 ", "19")` -> `("uu_tien", "51K-123.45")`; `xe_den("51K-123.45", "20")` -> `("thuong", "51K-123.45")`; `xe_den("51K-123.45", "50")` -> báo `Xe đã có trong hàng chờ`; `xe_den("sai", "10")` -> báo `Biển số không hợp lệ`.
  - `tien_sac(0)` -> `0`, `tien_sac(35)` -> `137500`.
- **Cách sửa:** thêm kiểm tra `if isinstance(pin_text, bool): raise ValueError("Pin phải là số nguyên từ 0 đến 100")` trước khi ép kiểu số nguyên và chạy lại bộ test để xác nhận.