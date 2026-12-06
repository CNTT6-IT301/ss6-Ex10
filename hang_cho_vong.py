"""Hàng chờ đơn của bếp trung tâm GrabFood, lưu bằng mảng vòng cố định."""
class KitchenQueue:
    def __init__(self, capacity):
        if type(capacity) is not int or capacity <= 0:
            raise ValueError("Sức chứa phải là số nguyên dương")
        self._capacity = capacity
        self._data = [None] * capacity
        self._head = 0
        self._size = 0

    def enqueue(self, code):
        if self.is_full():
            return False
        # O(1): tính thẳng ô ghi, quay vòng bằng phép %, không dồn phần tử
        tail = (self._head + self._size) % self._capacity
        self._data[tail] = code
        self._size += 1
        return True

    def dequeue(self):
        if self._size == 0:
            return None
        code = self._data[self._head]
        # Xóa tham chiếu để không giữ đơn đã nấu (bẫy 4)
        self._data[self._head] = None
        # O(1): chỉ dời chỉ số đầu hàng, không dồn đơn như pop(0)
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return code

    def peek(self):
        if self._size == 0:
            return None
        return self._data[self._head]

    def size(self):
        return self._size

    def is_full(self):
        return self._size == self._capacity

    def to_list(self):
        return [self._data[(self._head + k) % self._capacity] for k in range(self._size)]


queue = KitchenQueue(3)
print("Thêm 4 đơn:", [queue.enqueue(f"GF{i}") for i in range(1, 5)])
cooked = queue.dequeue()
print("Nấu:", cooked, "| đầu hàng:", queue.peek(), "| hàng:", queue.to_list())
print("Thêm GF5:", queue.enqueue("GF5"), "| hàng:", queue.to_list(), "| đầy:", queue.is_full())
print("Nấu hết:", [queue.dequeue() for _ in range(4)], "| còn:", queue.size())

big_queue = KitchenQueue(50)
cooked_count = 0
for i in range(200000):
    big_queue.enqueue(f"GF{i}")
    if big_queue.size() > 40:
        big_queue.dequeue()
        cooked_count += 1
print("200.000 đơn, đã nấu:", cooked_count, "| đang chờ:", big_queue.size(), "| đầu hàng:", big_queue.peek())
