"""Phần 1 (AI-0): lịch sạc trong ngày có Hoàn tác và Làm lại."""
from ctdl import LinkedStack


class LichSac:
    def __init__(self):
        self.ds_lich = []              # biển số theo thứ tự lượt sạc
        self._lich_su = LinkedStack()  # thao tác đã làm, gần nhất ở đỉnh
        self._lam_lai = LinkedStack()  # thao tác vừa hoàn tác, chờ làm lại

    def dat_lich(self, bien_so):
        """Thêm bien_so vào cuối danh sách, ghi ("dat", bien_so).
        Đã có trong danh sách thì báo ValueError("Xe đã có lịch sạc"), không ghi gì."""
        # HOAN_THIEN
        if bien_so in self.ds_lich:
            raise ValueError("Xe đã có lịch sạc")
        self.ds_lich.append(bien_so)
        self._lich_su.push(("dat", bien_so))
        self._lam_lai.clear()

    def huy_lich(self, bien_so):
        """Bỏ bien_so khỏi danh sách, ghi ("huy", bien_so, vi_tri), trả True. Không có thì trả False."""
        # HOAN_THIEN
        for vi_tri, bs in enumerate(self.ds_lich):
            if bs == bien_so:
                self.ds_lich.pop(vi_tri)
                self._lich_su.push(("huy", bien_so, vi_tri))
                self._lam_lai.clear()
                return True
        return False

    def hoan_tac(self):
        """Bỏ thao tác gần nhất, đưa danh sách về trước thao tác đó, đẩy thao tác vào _lam_lai, trả biển số.
        Không có thì trả None."""
        # HOAN_THIEN
        if self._lich_su.is_empty():
            return None
        thao_tac = self._lich_su.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            if bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
        elif loai == "huy":
            vi_tri = thao_tac[2]
            self.ds_lich.insert(vi_tri, bien_so)
        self._lam_lai.push(thao_tac)
        return bien_so

    def lam_lai(self):
        """Làm lại thao tác ở đỉnh _lam_lai, ghi lại vào _lich_su, trả biển số. Không có thì trả None."""
        # HOAN_THIEN
        if self._lam_lai.is_empty():
            return None
        thao_tac = self._lam_lai.pop()
        loai = thao_tac[0]
        bien_so = thao_tac[1]
        if loai == "dat":
            if bien_so not in self.ds_lich:
                self.ds_lich.append(bien_so)
        elif loai == "huy":
            if bien_so in self.ds_lich:
                self.ds_lich.remove(bien_so)
        self._lich_su.push(thao_tac)
        return bien_so