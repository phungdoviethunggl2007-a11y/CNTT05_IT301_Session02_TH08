
"""Chương trình menu dòng lệnh kiểm tra voucher Lazada."""
from voucher import (
    make_vouchers, issue, total_value,
    find_duplicates_v1, find_duplicates_v2, benchmark
)

SIZES = (1000, 2000, 4000)


def show_menu():
    print()
    print("===== LAZADA - KIỂM TRA VOUCHER ĐỢT 11.11 =====")
    print("1. Xem lô voucher")
    print("2. Phát thêm voucher")
    print("3. Kiểm tra mã trùng")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def view_menu(vouchers):
    print("1. Toàn bộ  2. k voucher gần nhất")
    choice = input("Chọn cách xem: ").strip()

    if choice == "1":
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        for i, voucher in enumerate(vouchers, start=1):
            print(f"{i}. {voucher[0]} | {voucher[1]}k")
        print(
            f"Tổng: {len(vouchers)} voucher, "
            f"giá trị {total_value(vouchers)}k"
        )

    elif choice == "2":
        try:
            k = int(input("Nhập số voucher cần xem: ").strip())
            if k <= 0:
                raise ValueError
        except ValueError:
            print("Lỗi: Số voucher phải là số nguyên dương")
            return
        if not vouchers:
            print("Lô voucher đang trống.")
            return
        recent = vouchers[-k:]
        for i, voucher in enumerate(reversed(recent), start=1):
            print(f"{i}. {voucher[0]} | {voucher[1]}k")
    else:
        print("Lựa chọn không hợp lệ.")


def duplicate_menu(vouchers):
    print("1. Giải pháp 1  2. Giải pháp 2")
    choice = input("Chọn giải pháp: ").strip()
    if choice == "1":
        duplicates = find_duplicates_v1(vouchers)
    elif choice == "2":
        duplicates = find_duplicates_v2(vouchers)
    else:
        print("Lựa chọn không hợp lệ.")
        return
    if not duplicates:
        print("Không có mã trùng.")
        return
    result = ", ".join(
        f"{code} ({count} lần)"
        for code, count in duplicates
    )
    print(f"Mã trùng: {result}")


def benchmark_menu():
    rows = benchmark(SIZES)
    print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
    previous_v1 = None
    previous_v2 = None
    for n, ms_v1, ms_v2 in rows:
        line = f"{n} | {ms_v1:.1f}"
        if previous_v1 is not None and previous_v1 > 0:
            line += f" (x{ms_v1 / previous_v1:.1f})"
        line += f" | {ms_v2:.1f}"
        if previous_v2 is not None and previous_v2 > 0:
            line += f" (x{ms_v2 / previous_v2:.1f})"
        print(line)
        previous_v1 = ms_v1
        previous_v2 = ms_v2


def main():
    vouchers = make_vouchers()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            view_menu(vouchers)
        elif choice == "2":
            code_text = input("Mã voucher: ")
            value_text = input("Giá trị (nghìn đồng): ")
            try:
                voucher = issue(vouchers, code_text, value_text)
                print(
                    f"Đã phát {voucher[0]} trị giá "
                    f"{voucher[1]}k. Lô có {len(vouchers)} voucher."
                )
            except ValueError as error:
                print(f"Lỗi: {error}")
        elif choice == "3":
            duplicate_menu(vouchers)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa lô voucher. Tạm biệt!")
            break
        else:
            print(
                "Lựa chọn không hợp lệ, "
                "vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    main()
