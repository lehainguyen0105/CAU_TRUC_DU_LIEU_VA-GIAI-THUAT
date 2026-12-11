"""Phần 2 (AI-1): tính tiền sạc theo bậc, bằng đệ quy."""

# Mỗi bậc: (số kWh của bậc, đơn giá đồng/kWh); bậc cuối không giới hạn (None).
BANG_GIA = [(10, 3500), (20, 4000), (None, 4500)]


def tien_sac(kwh, bang_gia=BANG_GIA):
    """Tiền sạc kwh (số nguyên >= 0) theo bảng giá bậc thang, tính bằng đệ quy trên bang_gia.
    Không dùng for, while, comprehension, sum(), map(), reduce().
    Ví dụ: tien_sac(35) = 10*3500 + 20*4000 + 5*4500 = 137500; tien_sac(0) = 0."""
    if not isinstance(kwh, int) or isinstance(kwh, bool) or kwh < 0:
        raise ValueError("kWh phải là số nguyên không âm")

    def tinh(so_kwh, bac):
        if so_kwh == 0:
            return 0
        gioi_han, don_gia = bang_gia[bac]
        if gioi_han is None:
            return so_kwh * don_gia
        if so_kwh <= gioi_han:
            return so_kwh * don_gia
        return gioi_han * don_gia + tinh(so_kwh - gioi_han, bac + 1)

    return tinh(kwh, 0)


def dinh_dang_tien(so_tien):
    """Có sẵn. 137500 -> "137.500đ"."""
    return f"{so_tien:,}".replace(",", ".") + "đ"
