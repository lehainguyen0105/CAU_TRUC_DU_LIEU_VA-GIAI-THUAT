"""Đối chiếu hai lời giải "khối lượng lớn thứ hai trong lô" của J&T Express bằng các lô sinh ngẫu nhiên theo hạt giống."""
import random


def second_brute(weights):
    """Có sẵn. Bản vét cạn (đúng, chậm): xếp bản sao rồi lấy phần tử áp chót; lô dưới 2 kiện trả None."""
    if len(weights) < 2:
        return None
    return sorted(weights)[-2]


def second_fast(weights):
    """Có sẵn. Bản nhanh đang chạy ở kho: duyệt một lượt, giữ hai khối lượng lớn nhất."""
    if len(weights) < 2:
        return None
    first, second = weights[0], None
    for value in weights[1:]:
        if value > first:
            first, second = value, first
        elif second is None or value > second:
            if value != first:
                second = value
    return second if second is not None else first


def second_new(weights):
    """Bản bạn viết lại: cùng kết quả với second_brute ở mọi lô, duyệt một lượt, không xếp, không sửa weights."""
    if len(weights) < 2:
        return None

    # Giữ hai giá trị lớn nhất theo thứ tự giảm dần (tính cả trường hợp trùng kỷ lục).
    first = None
    second = None
    for value in weights:
        if first is None or value >= first:
            second = first
            first = value
        elif second is None or value > second:
            second = value
    return second


def parse_weights(text):
    """text dạng "5 3 5": trả list khối lượng (kg), mỗi số từ 1 đến 1000, tối đa 30 kiện; để trống là lô rỗng."""
    stripped = text.strip()
    if not stripped:
        return []

    tokens = stripped.split()
    if len(tokens) > 30:
        raise ValueError("Một lô có tối đa 30 kiện")

    weights = []
    for token in tokens:
        if not token.isdigit() or not 1 <= int(token) <= 1000:
            raise ValueError(f"Khối lượng phải là số nguyên từ 1 đến 1000: {token}")
        weights.append(int(token))
    return weights


def parse_number(text, low, high, name):
    """Có sẵn. Đọc số nguyên từ low đến high; sai thì báo "<name> phải là số nguyên từ <low> đến <high>"."""
    t = text.strip()
    if not t.isdigit() or not low <= int(t) <= high:
        raise ValueError("%s phải là số nguyên từ %d đến %d" % (name, low, high))
    return int(t)


def random_case(rng, max_size, max_value):
    """Sinh một lô: gọi rng.randint(0, max_size) lấy số kiện, rồi với mỗi kiện gọi rng.randint(1, max_value). Chỉ dùng rng được truyền vào."""
    size = rng.randint(0, max_size)
    return [rng.randint(1, max_value) for _ in range(size)]


def compare(fast, brute, seed, rounds, max_size, max_value):
    """Tạo random.Random(seed), sinh rounds lô bằng random_case và so fast với brute trên BẢN SAO của từng lô. Trả (số lô sai, số thứ tự lô sai đầu tiên tính từ 1, lô sai đầu tiên); không lô nào sai thì (0, None, None)."""
    rng = random.Random(seed)
    wrong_count = 0
    first_index = None
    first_case = None

    for index in range(1, rounds + 1):
        case = random_case(rng, max_size, max_value)
        fast_result = fast(list(case))
        brute_result = brute(list(case))
        if fast_result != brute_result:
            wrong_count += 1
            if first_index is None:
                first_index = index
                first_case = case

    return wrong_count, first_index, first_case