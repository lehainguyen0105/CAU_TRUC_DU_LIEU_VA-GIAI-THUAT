"""Chỉnh sửa thứ tự danh sách phát: danh sách liên kết đơn, mỗi node giữ chuỗi "MÃ_BÀI - TÊN_BÀI"."""


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None    # bài đầu danh sách phát
        self.tail = None    # bài cuối danh sách phát
        self.size = 0       # số bài

    def _normalize_code(self, code):
        return code.strip().upper()

    def _format_song(self, norm_code, title):
        return f"{norm_code} - {title.strip()}"

    def _extract_code(self, song_value):
        return song_value.split(" - ", 1)[0]

    def _find_node(self, norm_code):
        current = self.head
        while current is not None:
            if self._extract_code(current.value) == norm_code:
                return current
            current = current.next
        return None

    def add_song(self, code, title):
        """Thêm một bài vào cuối danh sách phát. Trả về thông báo (xem đề, mục 2.1)."""
        norm_code = self._normalize_code(code)
        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        song_text = self._format_song(norm_code, title)
        new_node = Node(song_text)

        # Nối trực tiếp vào tail trong O(1) và cập nhật head, tail, size
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self.size += 1
        return f"Đã thêm: {song_text}"

    def insert_after(self, after_code, code, title):
        """Chèn một bài mới ngay sau bài có mã after_code. Trả về thông báo (xem đề, mục 2.2)."""
        norm_code = self._normalize_code(code)
        norm_after = self._normalize_code(after_code)

        # Bẫy 1: kiểm tra trùng mã bài cần chèn trước khi tìm bài mốc
        if self._find_node(norm_code) is not None:
            return f"Bài {norm_code} đã có trong danh sách phát."

        anchor = self._find_node(norm_after)
        if anchor is None:
            return f"Không tìm thấy bài {norm_after} để chèn sau."

        song_text = self._format_song(norm_code, title)
        new_node = Node(song_text)

        # Nối new_node.next trước để giữ phần phía sau, rồi bẻ anchor.next
        new_node.next = anchor.next
        anchor.next = new_node

        if anchor is self.tail:
            self.tail = new_node

        self.size += 1
        return f"Đã chèn: {song_text} (sau {norm_after})"

    def move_to_top(self, code):
        """Đưa bài có mã code lên đầu danh sách phát. Trả về thông báo (xem đề, mục 2.3)."""
        norm_code = self._normalize_code(code)
        if self.head is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."

        if self._extract_code(self.head.value) == norm_code:
            return f"Bài {norm_code} đã ở đầu danh sách phát."

        prev = self.head
        current = self.head.next
        while current is not None and self._extract_code(current.value) != norm_code:
            prev = current
            current = current.next

        if current is None:
            return f"Không tìm thấy bài {norm_code} trong danh sách phát."

        # Nếu gỡ node cuối thì lùi tail về prev
        if current is self.tail:
            self.tail = prev

        # Gỡ current khỏi vị trí hiện tại rồi gắn lên đầu danh sách
        prev.next = current.next
        current.next = self.head
        self.head = current

        return f"Đã đưa lên đầu: {current.value}"

    def to_lines(self):
        """Trả về list các dòng hiển thị danh sách phát (xem đề, mục 2.4)."""
        if self.head is None:
            return ["Danh sách phát đang trống."]

        lines = []
        index = 1
        current = self.head
        while current is not None:
            lines.append(f"{index}. {current.value}")
            index += 1
            current = current.next
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)