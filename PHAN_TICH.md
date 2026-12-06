# PHÂN TÍCH – KitchenQueue (hàng chờ vòng)

## 1. Phân tích Input/Output
| Hàm | Đầu vào | Trả về (thường) | Trả về trong các bẫy |
|---|---|---|---|
| KitchenQueue(capacity) | int dương | đối tượng hàng rỗng | 0, âm, float, str, None → ValueError("Sức chứa phải là số nguyên dương") |
| enqueue(code) | code: str (mã đơn) | True | Đầy → False, hàng giữ nguyên (bẫy 1); còn chỗ ở đầu vùng → True (bẫy 2); hàng 1 chỗ → True/False xen kẽ (bẫy 3) |
| dequeue() | không | mã đơn đầu hàng (str) | Rỗng → None (bẫy 1); sau khi lấy, ô cũ thành None (bẫy 4) |
| peek() | không | mã đơn đầu hàng, không xóa | Rỗng → None |
| size() | không | int, số đơn đang chờ | Rỗng → 0 |
| is_full() | không | bool | size == capacity → True |
| to_list() | không | list đơn từ đầu tới cuối hàng | Rỗng → [] |

## 2. Thiết kế giải pháp
Lưu thêm hai thông tin: `_head` (ô của đơn đầu hàng) và `_size` (số đơn đang chờ). Không cần lưu ô cuối vì tính được từ hai giá trị này.

Vùng lưu trữ 3 ô qua từng bước của bẫy 2 (capacity = 3):

| Bước | _data | _head | _size |
|---|---|---|---|
| Thêm A, B, C | [A, B, C] | 0 | 3 |
| Lấy 2 đơn (A, B) | [None, None, C] | 2 | 1 |
| Thêm D | [D, None, C] | 2 | 2 |
| Thêm E | [D, E, C] | 2 | 3 |

to_list đọc từ `_head`: C, D, E → đơn cũ trước, đơn mới sau.

Công thức:
- Ô ghi đơn mới: `tail = (head + size) % capacity`
- Ô đầu hàng sau khi lấy: `head = (head + 1) % capacity`

Phép `% capacity` làm "quay về đầu vùng": khi head + size chạm capacity (ô cuối + 1) thì kết quả quay về 0. Ví dụ bước thêm D: (2 + 1) % 3 = 0.

## 3. So sánh với list và pop(0)
Hàng 50 chỗ đầy, mỗi lần pop(0) dồn 49 tham chiếu. Lấy 200.000 đơn: 200.000 × 49 = 9.800.000 lần dịch (tối đa). Hàng vòng: 0 lần dịch, mỗi lần lấy chỉ đổi `_head`.

## 4. Nếu hàng tự mở rộng khi đầy
Không được chép nguyên mảng cũ sang đầu mảng mới, vì đơn đầu hàng không ở ô 0 và thứ tự sẽ sai. Phải chép theo thứ tự logic:
```python
for k in range(size):
    new_data[k] = old_data[(head + k) % old_capacity]
```
Sau đó đặt `head = 0`, `capacity = new_capacity`. Lúc này công thức ô ghi `(head + size) % capacity` dùng capacity mới.

## 5. Bộ dữ liệu thử
| # | Bẫy | Đầu vào | Kết quả mong đợi (tính tay) | Kết quả chạy thật |
|---|---|---|---|---|
| 1 | capacity sai | KitchenQueue(0) | ValueError("Sức chứa phải là số nguyên dương") | Đúng như mong đợi |
| 2 | 1 | capacity 2: thêm A, B, C | [True, True, False]; hàng [A, B] | [True, True, False]; [A, B] |
| 3 | 1 | capacity 2 rỗng: dequeue(), peek() | None, None | None, None |
| 4 | 2 | capacity 3: thêm A, B, C; lấy 2; thêm D, E | hàng [C, D, E]; đầy: True | [C, D, E]; True |
| 5 | 3 | capacity 1: thêm A, thêm B, lấy, thêm B, lấy, lấy | True, False, A, True, B, None | True, False, A, True, B, None |
| 6 | 4 | capacity 3: thêm A, B; lấy hết | _data = [None, None, None] | [None, None, None] |
| 7 | 5 | capacity 50: 200.000 lượt thêm và lấy | xong dưới 1 giây, len(_data) = 50 | khoảng 0,2 giây, len(_data) = 50 |

## 6. Độ phức tạp
| Thao tác | Thời gian |
|---|---|
| enqueue | O(1) |
| dequeue | O(1) |
| peek | O(1) |
| size | O(1) |
| is_full | O(1) |
| to_list | O(n), n = số đơn đang chờ |

Bộ nhớ phụ: O(capacity), cố định, không cấp thêm.
