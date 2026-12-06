import time
import pytest
from hang_cho_vong import KitchenQueue


def test_capacity_khong_hop_le():
    for bad in (0, -1, 2.5, "3", None):
        with pytest.raises(ValueError, match="Sức chứa phải là số nguyên dương"):
            KitchenQueue(bad)


def test_day_va_rong():
    queue = KitchenQueue(2)
    assert [queue.enqueue("A"), queue.enqueue("B"), queue.enqueue("C")] == [True, True, False]
    assert queue.to_list() == ["A", "B"]
    empty = KitchenQueue(2)
    assert empty.dequeue() is None
    assert empty.peek() is None


def test_thu_tu_vao_truoc_ra_truoc():
    queue = KitchenQueue(3)
    for code in ("A", "B", "C"):
        queue.enqueue(code)
    assert [queue.dequeue(), queue.dequeue(), queue.dequeue()] == ["A", "B", "C"]


def test_dung_cho_trong_o_dau():
    queue = KitchenQueue(3)
    for code in ("A", "B", "C"):
        queue.enqueue(code)
    queue.dequeue()
    queue.dequeue()
    assert queue.enqueue("D") is True
    assert queue.enqueue("E") is True
    assert queue.is_full()
    assert queue.to_list() == ["C", "D", "E"]
    assert queue.peek() == "C"


def test_hang_mot_cho():
    queue = KitchenQueue(1)
    for i in range(5):
        assert queue.enqueue(f"GF{i}") is True
        assert queue.enqueue("X") is False
        assert queue.dequeue() == f"GF{i}"
        assert queue.dequeue() is None


def test_khong_giu_tham_chieu_thua():
    queue = KitchenQueue(3)
    for code in ("A", "B", "C", "D"):
        queue.enqueue(code)
    while queue.size() > 0:
        queue.dequeue()
    assert queue._data == [None, None, None]


def test_peek_size_to_list_khong_doi_hang():
    queue = KitchenQueue(4)
    queue.enqueue("A")
    queue.enqueue("B")
    assert queue.peek() == "A"
    assert queue.size() == 2
    assert queue.to_list() == ["A", "B"]
    assert queue.size() == 2
    assert not queue.is_full()


def test_hieu_nang_va_khong_doi_vung_luu_tru():
    queue = KitchenQueue(50)
    start = time.perf_counter()
    for i in range(200000):
        queue.enqueue(i)
        if queue.size() > 40:
            queue.dequeue()
    assert time.perf_counter() - start < 1
    assert len(queue._data) == 50
    assert queue.peek() == 199960
