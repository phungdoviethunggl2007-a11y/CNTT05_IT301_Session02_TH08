
"""Nghiệp vụ kiểm tra mã voucher phát trùng trong một đợt khuyến mãi của Lazada."""
import timeit

SAMPLE_VOUCHERS = [
    ["LZ8K2Q1A", 50], ["LZ3M9P0B", 20], ["LZ8K2Q1A", 50], ["LZ7T4R2C", 100],
    ["LZ3M9P0B", 20], ["LZ1X5W6D", 10], ["LZ8K2Q1A", 50],
]
VALUES = (10, 20, 50, 100)


def make_vouchers():
    """Trả về bản sao lô voucher mẫu."""
    return [v[:] for v in SAMPLE_VOUCHERS]


def make_big_vouchers(n):
    """Tạo lô giả lập n voucher."""
    return [[f"LZ{(k * 7919) % (n - n // 100):06d}", 10] for k in range(n)]


def issue(vouchers, code_text, value_text):
    """Phát thêm voucher vào cuối lô."""
    code = code_text.strip().upper()
    value_text = value_text.strip()

    # Kiểm tra mã voucher
    if (len(code) != 8 or not code.startswith("LZ")
            or not code.isascii() or not code.isalnum()):
        raise ValueError(
            "Mã voucher phải có 8 ký tự chữ hoặc số, bắt đầu bằng LZ"
        )

    # Kiểm tra giá trị voucher
    if not value_text.isascii() or not value_text.isdigit():
        raise ValueError(
            "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"
        )
    value = int(value_text)
    if value not in VALUES:
        raise ValueError(
            "Giá trị phải là 10, 20, 50 hoặc 100 (nghìn đồng)"
        )
    voucher = [code, value]
    vouchers.append(voucher)
    return voucher


def total_value(vouchers):
    """Tính tổng giá trị lô voucher."""
    total = 0
    for voucher in vouchers:
        total += voucher[1]
    return total


def find_duplicates_v1(vouchers):
    """Giải pháp 1: dùng count để đếm số lần xuất hiện."""
    result = []
    codes = [voucher[0] for voucher in vouchers]
    for code in codes:
        count = codes.count(code)
        if count > 1 and not any(item[0] == code for item in result):
            result.append((code, count))
    result.sort(key=lambda item: item[0])
    return result


def find_duplicates_v2(vouchers):
    """Giải pháp 2: sắp xếp mã rồi đếm các mã liền kề."""
    codes = [voucher[0] for voucher in vouchers]
    codes.sort()
    result = []
    i = 0
    while i < len(codes):
        count = 1
        j = i + 1
        while j < len(codes) and codes[j] == codes[i]:
            count += 1
            j += 1
        if count > 1:
            result.append((codes[i], count))
        i = j
    return result

def benchmark(sizes, number=1):
    """Đo thời gian chạy hai giải pháp."""
    rows = []
    for n in sizes:
        vouchers = make_big_vouchers(n)
        time_v1 = timeit.timeit(
            lambda: find_duplicates_v1(vouchers),
            number=number
        )
        time_v2 = timeit.timeit(
            lambda: find_duplicates_v2(vouchers),
            number=number
        )
        ms_v1 = time_v1 * 1000 / number
        ms_v2 = time_v2 * 1000 / number
        rows.append((n, ms_v1, ms_v2))

    return rows
