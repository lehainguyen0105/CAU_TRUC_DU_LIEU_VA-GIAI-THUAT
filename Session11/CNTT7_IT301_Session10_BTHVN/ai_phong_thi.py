"""Bốn hàm tiện ích cho phòng thi (Phần C, AI-2)."""


def note(room, text):
    """Ghi một dòng text (ví dụ "SU_CO HV2001") vào nhật ký phòng thi."""
    # Ghi vào cuối deque để giữ đúng quy ước dòng cũ ở trái, dòng mới ở phải.
    room.log.append(text)


def peek_next(room):
    """Trả về mã thí sinh đứng đầu hàng chờ, không lấy ra. Hàng chờ rỗng: trả None."""
    if not room.waiting:
        return None
    return room.waiting[0]


def move_all_to_backup(room):
    """Phòng thi gặp sự cố: chuyển cả hàng chờ sang phòng dự bị.

    Trả về list mã theo thứ tự hàng chờ; hàng chờ của phòng trở thành rỗng.
    """
    # Chuyển sang list một lần O(n) rồi xóa sạch deque, tránh pop(0) tốn O(n^2).
    moved = list(room.waiting)
    room.waiting.clear()
    return moved


def waiting_position(room, code):
    """Vị trí của code trong hàng chờ, đếm từ 1 ở đầu hàng. Không có: trả None."""
    for idx, waiting_code in enumerate(room.waiting, start=1):
        if waiting_code == code:
            return idx
    return None