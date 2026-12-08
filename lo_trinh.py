
"""Nghiệp vụ lộ trình giao hàng trong ngày của một tài xế Ahamove.

Lộ trình là list tên các điểm dừng theo thứ tự đi.
Các thao tác tự dịch phần tử bằng vòng lặp và đếm số lần dịch.
"""

SAMPLE = ["Kho Quận 1", "Chợ Bến Thành", "Nhà thờ Đức Bà", "Landmark 81", "Thảo Điền"]


def make_route():
    """Có sẵn. Trả về bản sao lộ trình mẫu."""
    return SAMPLE[:]


def check_name(name):
    """Có sẵn. Kiểm tra tên điểm dừng."""
    name = name.strip()
    if not name or len(name) > 40:
        raise ValueError("Tên điểm dừng phải có từ 1 đến 40 ký tự")
    return name


def insert_stop(route, pos, name):
    """Chèn điểm dừng và trả về số điểm phải dịch sang phải."""
    n = len(route)

    if pos < 1 or pos > n + 1:
        raise ValueError(f"Vị trí phải từ 1 đến {n + 1}")

    name = check_name(name)

    route.append("")

    count = 0

    for i in range(n, pos - 1, -1):
        route[i] = route[i - 1]
        count += 1

    route[pos - 1] = name

    return count


def remove_stop(route, pos):
    """Xóa điểm dừng và trả về tên điểm cùng số điểm phải dịch."""
    n = len(route)

    if n == 0 or pos < 1 or pos > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    removed_name = route[pos - 1]
    count = 0

    for i in range(pos - 1, n - 1):
        route[i] = route[i + 1]
        count += 1

    route.pop()

    return removed_name, count


def reverse_range(route, i, j):
    """Đảo ngược đoạn từ i đến j tại chỗ, trả về số lần đổi chỗ."""
    count = 0

    while i < j:
        temp = route[i]
        route[i] = route[j]
        route[j] = temp

        count += 1
        i += 1
        j -= 1

    return count


def reverse_route(route):
    """Đảo ngược toàn bộ lộ trình tại chỗ."""
    return reverse_range(route, 0, len(route) - 1)


def rotate_route(route, k):
    """Xoay lộ trình để bắt đầu từ điểm thứ k bằng ba lần đảo đoạn."""
    n = len(route)

    if k < 1 or k > n:
        raise ValueError(f"Vị trí phải từ 1 đến {n}")

    if k == 1:
        return 0

    count = 0

    count += reverse_range(route, 0, k - 2)

    count += reverse_range(route, k - 1, n - 1)

    # Bước 3: Đảo toàn bộ lộ trình
    count += reverse_range(route, 0, n - 1)

    return count
