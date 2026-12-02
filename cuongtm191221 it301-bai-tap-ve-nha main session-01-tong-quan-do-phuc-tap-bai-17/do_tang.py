"""Phân loại độ phức tạp của báo cáo từ các lần đo số bước, cho nhóm hiệu năng của Shopee."""


# Kiểm tra dữ liệu hợp lệ và trả về bản sao đã sắp xếp theo n tăng dần
def check_measurements(measurements):
    """Trả về bản sao các lần đo đã xếp theo n tăng dần; báo ValueError nếu số đo không hợp lệ (xem đề, mục 2.1)."""
    # Kiểm tra số lần đo >=3
    if len(measurements) < 3:
        raise ValueError("Cần ít nhất 3 lần đo.")

    # Số bước phải lớn hơn 0
    for n, steps in measurements:
        if steps <= 0:
            raise ValueError("Số bước phải lớn hơn 0.")

    sorted_measurements = sorted(measurements, key=lambda item: item[0])

    for i in range(1, len(sorted_measurements)):
        if sorted_measurements[i][0] != sorted_measurements[i - 1][0] * 2:
            raise ValueError("Các lần đo phải có n tăng gấp đôi.")

    return sorted_measurements


# Tính tỉ lệ số bước giữa 2 lần đo liên tiếp
def growth_ratios(measurements):
    """Trả về list tỉ lệ số bước giữa hai lần đo liên tiếp, làm tròn 2 chữ số (xem đề, mục 2.2)."""
    sorted_measurements = check_measurements(measurements)

    ratios = []

    for i in range(1, len(sorted_measurements)):
        ratio = round(sorted_measurements[i][1] / sorted_measurements[i - 1][1], 2)
        ratios.append(ratio)

    return ratios


# Dựa vào tỉ lệ trung bình để phân loại big-o
def classify(measurements):
    """Trả về lớp độ phức tạp theo bảng quy tắc ở mục 2.3 của đề."""
    sorted_measurements = check_measurements(measurements)

    # Kiểm tra trường hợp O(1)
    if all(
        sorted_measurements[0][1] == sorted_measurements[i][1]
        for i in range(1, len(sorted_measurements))
    ):
        return "O(1)"

    # Tính các tỉ lệ tăng trưởng
    ratios = growth_ratios(measurements)

    if any(ratio < 1 for ratio in ratios):
        return "Không xác định"

    # Tính tỉ lệ trung bình
    average_ratio = sum(ratios) / len(ratios)

    # Phân loại độ phức tạp
    if average_ratio < 1.5:
        return "O(log n)"
    elif average_ratio < 2.15:
        return "O(n)"
    elif average_ratio < 3:
        return "O(n log n)"
    elif average_ratio < 5:
        return "O(n^2)"
    else:
        return "Không xác định"


def report_line(name, measurements):
    try:
        result = classify(measurements)

        if result == "O(1)":
            average_ratio = 1.0
        else:
            ratios = growth_ratios(measurements)
            average_ratio = sum(ratios) / len(ratios)

        return f"{name}: {result} (tỉ lệ trung bình {average_ratio:.2f})"

    except ValueError as error:
        return f"{name}: số đo không hợp lệ - {error}"


if __name__ == "__main__":
    reports = {
        "in_tieu_de": [(1000, 4), (2000, 4), (4000, 4), (8000, 4)],
        "tim_don": [(1000, 10), (2000, 11), (4000, 12), (8000, 13)],
        "tong_doanh_thu": [(1000, 1002), (2000, 2002), (4000, 4002), (8000, 8002)],
        "xep_hang": [(1000, 9976), (2000, 21952), (4000, 47904), (8000, 103808)],
        "don_trung": [(4000, 7998000), (1000, 499500), (2000, 1999000)],
        "do_nham": [(1000, 500), (3000, 1500), (9000, 4500)],
        "thieu_so_do": [(1000, 10), (2000, 20)],
        "giam_dan": [(1000, 90), (2000, 60), (4000, 30)],
    }
    for name, data in reports.items():
        print(report_line(name, data))
    print("Tỉ lệ của don_trung:", growth_ratios(reports["don_trung"]))
    print("Số đo don_trung giữ nguyên thứ tự:", reports["don_trung"][0])
