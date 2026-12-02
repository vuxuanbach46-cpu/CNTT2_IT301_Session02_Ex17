# Phân tích và thiết kế: phân loại độ phức tạp từ số đo

## 1. Input / Output

## 2. Tỉ lệ của từng lớp khi n tăng gấp đôi; vì sao các ngưỡng tách được các lớp

| Lớp          | Số bước n = 1.000 | n = 2.000 | Tỉ lệ |
| ------------ | ----------------: | --------: | ----: |
| `O(1)`       |                 1 |         1 |     1 |
| `O(log n)`   |              9,97 |     10,97 |  1,10 |
| `O(n)`       |             1.000 |     2.000 |     2 |
| `O(n log n)` |             9.966 |    21.932 |  2,20 |
| `O(n²)`      |         1.000.000 | 4.000.000 |     4 |

Các số liệu trên là giá trị xấp xỉ, dùng để minh họa mức tăng trưởng lý thuyết.

Khi `n` tăng gấp đôi, số bước của mỗi lớp tăng theo một mức khác nhau:

- `O(1)`: Số bước không đổi nên tỉ lệ bằng 1.
- `O(log n)`: Số bước chỉ tăng một lượng nhỏ nên tỉ lệ xấp xỉ 1.
- `O(n)`: Số bước tăng gấp đôi nên tỉ lệ bằng 2.
- `O(n log n)`: Số bước tăng hơn gấp đôi một chút nên tỉ lệ xấp xỉ 2,20 tại `n = 1.000`.
- `O(n²)`: Số bước tăng gấp bốn nên tỉ lệ bằng 4.

**Giải thích các ngưỡng phân loại:**

| Ngưỡng         | Ý nghĩa                                                           |
| -------------- | ----------------------------------------------------------------- |
| Nhỏ hơn `1.5`  | Nhóm tăng trưởng chậm như `O(log n)`                              |
| Nhỏ hơn `2.15` | Gần mức tăng gấp đôi của `O(n)`                                   |
| Nhỏ hơn `3`    | Nhóm `O(n log n)`, tăng hơn tuyến tính nhưng chưa gần mức gấp bốn |
| Nhỏ hơn `5`    | Nhóm `O(n²)`, có tỉ lệ lý thuyết gần 4                            |
| Từ `5` trở lên | Không khớp các nhóm đã định nghĩa                                 |

Các ngưỡng được chọn để phân biệt tương đối các mức tăng trưởng. Đây là phương pháp phân loại dựa trên dữ liệu đo, không phải bằng chứng chắc chắn về độ phức tạp của thuật toán.

## 3. Vì sao check_measurements trả về bản sao

Hàm sử dụng `sorted()` để tạo danh sách mới đã được sắp xếp theo `n` tăng dần, thay vì sử dụng `list.sort()` để sắp xếp trực tiếp danh sách ban đầu.

Lý do:

- Không làm thay đổi dữ liệu gốc do người gọi cung cấp.
- Tránh gây ảnh hưởng đến những đoạn chương trình khác đang sử dụng danh sách ban đầu.
- Có thể sắp xếp dữ liệu để tính toán mà vẫn giữ nguyên thứ tự ban đầu.

Ví dụ, dữ liệu đầu vào:

```python
don_trung = [
    (4000, 7998000),
    (1000, 499500),
    (2000, 1999000)
]
```

Sau khi gọi `check_measurements(don_trung)`, danh sách trả về được sắp xếp thành:

```python
[
    (1000, 499500),
    (2000, 1999000),
    (4000, 7998000)
]
```

Trong khi đó, `don_trung` ban đầu vẫn giữ nguyên thứ tự.

## 4. Độ phức tạp

Gọi `m` là số lần đo trong danh sách.

| Hàm                  | Thời gian    | Bộ nhớ phụ |
| -------------------- | ------------ | ---------- |
| `check_measurements` | `O(m log m)` | `O(m)`     |
| `growth_ratios`      | `O(m log m)` | `O(m)`     |
| `classify`           | `O(m log m)` | `O(m)`     |
| `report_line`        | `O(m log m)` | `O(m)`     |

**Giải thích:**

- `check_measurements`: Duyệt danh sách để kiểm tra dữ liệu mất `O(m)`. Sắp xếp bằng `sorted()` mất `O(m log m)` và tạo danh sách mới cần `O(m)` bộ nhớ phụ.
- `growth_ratios`: Gọi `check_measurements()` nên có thời gian `O(m log m)`. Vòng lặp tính tỉ lệ mất `O(m)`, danh sách `ratios` cần `O(m)` bộ nhớ.
- `classify`: Gọi `check_measurements()` và `growth_ratios()`. Các thao tác sắp xếp và tính tỉ lệ vẫn có tổng thời gian `O(m log m)`.
- `report_line`: Gọi `classify()` và có thể gọi thêm `growth_ratios()`. Vì vậy, thời gian vẫn là `O(m log m)`.

Các hàm có thể thực hiện kiểm tra hoặc sắp xếp lặp lại, nhưng điều đó không làm thay đổi bậc độ phức tạp Big-O.

## 5. Nghiên cứu mở rộng: timeit và time.perf_counter

### 5.1. So sánh hai công cụ

### 5.2. Chương trình đo thời gian nghien_cuu.py

Tạo file `nghien_cuu.py` cùng thư mục với `do_tang.py`.

```python
import sys
import platform
import timeit

from do_tang import classify


# Hàm có độ phức tạp O(n)
def linear_function(n):
    total = 0

    for i in range(n):
        total += i

    return total


# Hàm có độ phức tạp O(n^2)
def quadratic_function(n):
    total = 0

    for i in range(n):
        for j in range(n):
            total += 1

    return total


# Đo thời gian và lấy kết quả nhỏ nhất
def measure_time(func, n):
    timer = timeit.Timer(lambda: func(n))

    times = timer.repeat(repeat=5, number=1)

    return min(times)


if __name__ == "__main__":
    print("Python:", sys.version)
    print("Máy đo:", platform.platform())
    print("Bộ xử lý:", platform.processor())

    sizes = [1000, 2000, 4000, 8000]

    functions = {
        "O(n)": linear_function,
        "O(n^2)": quadratic_function
    }

    for name, func in functions.items():
        measurements = []

        print(f"\nHàm {name}")

        for n in sizes:
            elapsed = measure_time(func, n)

            measurements.append((n, elapsed))

            print(f"n = {n}: {elapsed:.8f} giây")

        print("Kết quả classify:", classify(measurements))
```

Chạy chương trình:

```bash
python nghien_cuu.py
```

### 5.3. Bảng kết quả đo

Điền thời gian thực tế mà chương trình in ra vào bảng sau:

| Hàm     | n = 1.000    | n = 2.000    | n = 4.000    | n = 8.000    | classify     |
| ------- | ------------ | ------------ | ------------ | ------------ | ------------ |
| `O(n)`  | Điền kết quả | Điền kết quả | Điền kết quả | Điền kết quả | Điền kết quả |
| `O(n²)` | Điền kết quả | Điền kết quả | Điền kết quả | Điền kết quả | Điền kết quả |

Không nên tự điền số liệu thời gian ước lượng vì kết quả phụ thuộc vào CPU, hệ điều hành, phiên bản Python và các chương trình đang chạy trên máy.

### 5.4. Phiên bản Python và máy đo

Sau khi chạy `nghien_cuu.py`, chương trình sẽ in ra thông tin môi trường đo.

Điền kết quả thực tế vào đây:

- Phiên bản Python: lấy từ dòng `Python`.
- Hệ điều hành và thông tin máy: lấy từ dòng `Máy đo`.
- Bộ xử lý: lấy từ dòng `Bộ xử lý`.

### 5.5. Vì sao phân loại bằng thời gian kém ổn định?

Phân loại bằng thời gian chạy thực tế kém ổn định hơn phân loại bằng số bước vì:

1. **Ảnh hưởng từ phần cứng:** Máy có CPU mạnh thường thực thi nhanh hơn máy có CPU yếu.
2. **Ảnh hưởng từ hệ điều hành:** Các tiến trình chạy nền có thể chiếm CPU và làm chương trình chậm hơn.
3. **Ảnh hưởng từ môi trường Python:** Phiên bản Python và cách triển khai có thể làm thay đổi tốc độ thực thi.
4. **Thời gian thực thi nhỏ:** Với những hàm chạy rất nhanh, chi phí gọi hàm và đo thời gian có thể chiếm một phần đáng kể kết quả.
5. **Nhiễu trong quá trình đo:** Cùng một đoạn code có thể cho kết quả khác nhau ở những lần chạy khác nhau.

Vì vậy, số bước thực hiện là cơ sở ổn định hơn để phân loại mức tăng trưởng lý thuyết. Thời gian chạy thực tế chỉ nên dùng để tham khảo và kiểm chứng xu hướng.
