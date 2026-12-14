"""Phần 2 (AI-1): đo thời gian lấy hết n phần tử bằng ba cách cài hàng đợi."""
import timeit
from collections import deque
from ctdl import LinkedQueue


def do_goi_het(cac_n):
    """Với từng n: dựng sẵn (không tính giờ) list, LinkedQueue, deque có n phần tử; đo (ms) việc lấy hết
    từ đầu bằng pop(0), dequeue(), popleft() (mỗi cách đo 1 lần bằng timeit, number=1).
    Trả về list bộ (n, ms_list, ms_linked, ms_deque), mỗi số làm tròn 1 chữ số thập phân."""
    # HOAN_THIEN
    ket_qua = []

    for n in cac_n:
        ds = list(range(n))

        lq = LinkedQueue()
        for i in range(n):
            lq.enqueue(i)

        dq = deque(range(n))

        def lay_het_list():
            while ds:
                ds.pop(0)

        def lay_het_linked():
            while not lq.is_empty():
                lq.dequeue()

        def lay_het_deque():
            while dq:
                dq.popleft()

        t_list = timeit.timeit(lay_het_list, number=1) * 1000
        t_linked = timeit.timeit(lay_het_linked, number=1) * 1000
        t_deque = timeit.timeit(lay_het_deque, number=1) * 1000

        ket_qua.append(
            (
                n,
                round(t_list, 1),
                round(t_linked, 1),
                round(t_deque, 1),
            )
        )

    return ket_qua