"""Công cụ đo số phép so sánh của ba thuật toán sắp xếp cho nhóm hạ tầng Lazada."""
import random

KINDS = ["xáo trộn", "gần xếp xong", "đã xếp", "xếp ngược"]
NAMES = {"selection": "Selection", "bubble": "Bubble", "insertion": "Insertion"}


def make_data(kind, n, seed=15):
    """Tạo dữ liệu có thể tái lập cho mỗi loại."""
    if kind not in KINDS:
        raise ValueError(f"Loại dữ liệu không hợp lệ: {kind}")

    base = random.Random(seed).sample(range(max(1000, 10 * n)), n)
    if kind == "xáo trộn":
        return base

    _insertion(base)
    if kind == "xếp ngược":
        base.reverse()
    elif kind == "gần xếp xong" and n >= 2:
        rng = random.Random(seed + 1)
        for _ in range(5):
            k = rng.randrange(n - 1)
            base[k], base[k + 1] = base[k + 1], base[k]
    return base


def _selection(values):
    comparisons = 0
    for i in range(len(values) - 1):
        min_index = i
        for j in range(i + 1, len(values)):
            comparisons += 1
            if values[j] < values[min_index]:
                min_index = j
        values[i], values[min_index] = values[min_index], values[i]
    return comparisons


def _bubble(values):
    comparisons = 0
    for end in range(len(values) - 1, 0, -1):
        swapped = False
        for j in range(end):
            comparisons += 1
            if values[j] > values[j + 1]:
                values[j], values[j + 1] = values[j + 1], values[j]
                swapped = True
        if not swapped:
            break
    return comparisons


def _insertion(values):
    comparisons = 0
    for i in range(1, len(values)):
        key = values[i]
        j = i - 1
        while j >= 0:
            comparisons += 1
            if values[j] <= key:
                break
            values[j + 1] = values[j]
            j -= 1
        values[j + 1] = key
    return comparisons


_COUNTERS = {"selection": _selection, "bubble": _bubble, "insertion": _insertion}


def count(algorithm, data):
    """Đếm phép so sánh phần tử trên một bản chép."""
    if algorithm not in _COUNTERS:
        raise ValueError(f"Thuật toán không hợp lệ: {algorithm}")
    return _COUNTERS[algorithm](list(data))


def growth(algorithm, kind, n):
    """So sánh số đếm khi tăng kích thước từ n lên 2n."""
    if n < 2:
        return "Không đủ dữ liệu"
    first = count(algorithm, make_data(kind, n))
    second = count(algorithm, make_data(kind, 2 * n))
    return f"{first} -> {second} (×{second / first:.2f})"


def recommend(n):
    """Trả về một dòng kết quả cho mỗi loại dữ liệu."""
    lines = []
    for kind in KINDS:
        data = make_data(kind, n)
        counts = [count(algorithm, data) for algorithm in NAMES]
        minimum = min(counts)
        winners = [name for name, total in zip(NAMES.values(), counts)
                   if total == minimum]
        choice = "như nhau" if len(winners) == len(NAMES) else " hoặc ".join(winners)
        totals = " / ".join(str(total) for total in counts)
        lines.append(f"{kind}: {totals} -> {choice}")
    return lines


if __name__ == "__main__":
    print("\n".join(recommend(100)))
    print("Insertion, gần xếp xong:", growth("insertion", "gần xếp xong", 100))
    print("Selection, đã xếp:", growth("selection", "đã xếp", 100))
    print("n = 1:", growth("bubble", "xáo trộn", 1))
    data = make_data("xáo trộn", 5)
    print(data, count("bubble", data), data)
    for bad in (("heap", data), ("insertion", None)):
        try:
            print(count(*bad) if bad[1] is not None else make_data("ngẫu nhiên", 5))
        except ValueError as error:
            print(error)
