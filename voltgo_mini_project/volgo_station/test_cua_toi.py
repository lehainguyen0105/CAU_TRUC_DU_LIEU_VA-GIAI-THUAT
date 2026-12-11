"""Một vài trường hợp biên do em tự kiểm tra cho các cấu trúc dữ liệu."""
import pytest

from ctdl import LinkedQueue, LinkedStack
from lich_sac import LichSac
from tram_sac import TramSac
from tien_sac import tien_sac
from ai_thong_ke import bo_phien_xong


def test_queue_rong_va_xoa_phan_tu_cuoi():
    hang = LinkedQueue()
    with pytest.raises(IndexError):
        hang.dequeue()
    hang.enqueue("A")
    assert hang.roi_hang("A") is True
    assert hang.is_empty()
    hang.enqueue("B")
    assert hang.dequeue() == "B"
    assert hang.is_empty()


def test_stack_clear():
    ngan_xep = LinkedStack()
    ngan_xep.push(1)
    ngan_xep.clear()
    assert ngan_xep.size() == 0
    with pytest.raises(IndexError):
        ngan_xep.pop()


def test_huy_lich_va_hoan_tac_giu_dung_vi_tri():
    lich = LichSac()
    lich.dat_lich("A")
    lich.dat_lich("B")
    lich.dat_lich("C")
    assert lich.huy_lich("B") is True
    assert lich.hoan_tac() == "B"
    assert lich.ds_lich == ["A", "B", "C"]


def test_uu_tien_khong_chan_xe_thuong_lau():
    tram = TramSac()
    tram.xe_den("51K-111.11", "10")
    tram.xe_den("51K-222.22", "10")
    tram.xe_den("51K-333.33", "10")
    tram.xe_den("30A-111.11", "80")
    tram.xe_den("51K-444.44", "10")
    assert tram.goi_xe() == "51K-111.11"
    assert tram.goi_xe() == "51K-222.22"
    assert tram.goi_xe() == "51K-333.33"
    assert tram.goi_xe() == "30A-111.11"
    assert tram.goi_xe() == "51K-444.44"


def test_tien_sac_moc_bac_va_bang_rong():
    assert tien_sac(0) == 0
    assert tien_sac(10) == 35000
    assert tien_sac(30) == 115000


def test_bo_phien_xong_khong_sua_danh_sach_goc():
    ds = [{"trang_thai": "xong"}, {"trang_thai": "dang_sac"},
          {"trang_thai": "xong"}]
    ket_qua = bo_phien_xong(ds)
    assert ket_qua == [{"trang_thai": "dang_sac"}]
    assert len(ds) == 3
