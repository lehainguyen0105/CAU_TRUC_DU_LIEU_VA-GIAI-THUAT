"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    ket_qua = []
    for n in cac_n:
        ds_mau = list(range(n))
        hang_mau = LinkedQueue()
        for i in range(n):
            hang_mau.enqueue(i)
        deque_mau = deque(range(n))

        def lay_list():
            du_lieu = ds_mau
            while du_lieu:
                du_lieu.pop(0)

        def lay_linked():
            du_lieu = hang_mau
            while not du_lieu.is_empty():
                du_lieu.dequeue()

        def lay_deque():
            du_lieu = deque_mau
            while du_lieu:
                du_lieu.popleft()

        ms_list = round(timeit.timeit(lay_list, number=1) * 1000, 1)
        ms_linked = round(timeit.timeit(lay_linked, number=1) * 1000, 1)
        ms_deque = round(timeit.timeit(lay_deque, number=1) * 1000, 1)
        ket_qua.append((n, ms_list, ms_linked, ms_deque))
    return ket_qua
