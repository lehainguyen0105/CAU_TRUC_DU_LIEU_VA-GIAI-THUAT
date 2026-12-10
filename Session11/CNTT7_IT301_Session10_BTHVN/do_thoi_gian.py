"""Đo thời gian move_all_to_backup với n = 25000, 50000, 100000 bằng timeit."""

import timeit
from phong_thi import ExamRoom


def build_room(n):
    room = ExamRoom(capacity=100, log_size=50)
    for i in range(n):
        room.waiting.append(f"HV{i:06d}")
    return room


def measure_ai_pop0(n):
    def run_once():
        room = build_room(n)
        queue = list(room.waiting)
        moved = []
        while queue:
            moved.append(queue.pop(0))
        room.waiting.clear()
        return moved

    return timeit.timeit(run_once, number=5) * 1000 / 5


def measure_fixed(n):
    def run_once():
        room = build_room(n)
        moved = list(room.waiting)
        room.waiting.clear()
        return moved

    return timeit.timeit(run_once, number=5) * 1000 / 5


if __name__ == "__main__":
    print(f"{'n':>7} | {'Bản AI (ms)':>12} | {'Bản sửa (ms)':>13}")
    print("-" * 40)
    for n in (25_000, 50_000, 100_000):
        print(f"{n:>7} | {measure_ai_pop0(n):>12.2f} | {measure_fixed(n):>13.2f}")