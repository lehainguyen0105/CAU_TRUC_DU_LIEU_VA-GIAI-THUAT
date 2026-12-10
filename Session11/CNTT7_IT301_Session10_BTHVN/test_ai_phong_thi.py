"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


def test_em_peek_next_empty():
    room = ExamRoom(capacity=2, log_size=3)
    assert peek_next(room) is None
    assert list(room.waiting) == []


def test_em_note_log_order_when_full():
    room = ExamRoom(capacity=2, log_size=3)
    note(room, "DONG_1")
    note(room, "DONG_2")
    note(room, "DONG_3")
    note(room, "DONG_4")
    assert list(room.log) == ["DONG_2", "DONG_3", "DONG_4"]


def test_em_move_all_to_backup_empty_and_after():
    room = ExamRoom(capacity=2, log_size=4)
    assert move_all_to_backup(room) == []
    assert list(room.waiting) == []

    room_full = room_waiting(["HV1001", "HV1002"])
    assert move_all_to_backup(room_full) == ["HV1001", "HV1002"]
    assert list(room_full.waiting) == []
    assert peek_next(room_full) is None


def test_em_waiting_position_empty_and_duplicate():
    empty_room = ExamRoom(capacity=2, log_size=3)
    assert waiting_position(empty_room, "HV1001") is None

    dup_room = room_waiting(["HV1001", "HV1002", "HV1001"])
    assert waiting_position(dup_room, "HV1001") == 1