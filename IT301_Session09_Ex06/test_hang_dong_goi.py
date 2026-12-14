import pytest
from hang_dong_goi import PackingQueue


def test_one_order():
    q = PackingQueue()
    q.enqueue("TK201")
    assert q.peek() == "TK201"
    assert q.size() == 1
    assert q.dequeue() == "TK201"
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None


def test_dequeue_all_then_enqueue_again():
    q = PackingQueue()
    q.enqueue("TK301")
    q.enqueue("TK302")
    assert q.dequeue() == "TK301"
    assert q.dequeue() == "TK302"
    assert q.head is None
    assert q.tail is None
    q.enqueue("TK303")
    assert q.peek() == "TK303"
    assert q.dequeue() == "TK303"
    assert q.size() == 0


def test_peek_empty_queue():
    q = PackingQueue()
    with pytest.raises(IndexError, match="^hàng đợi rỗng$"):
        q.peek()


def test_interleaved_enqueue_dequeue():
    q = PackingQueue()
    q.enqueue("A")
    q.enqueue("B")
    assert q.dequeue() == "A"
    q.enqueue("C")
    assert q.dequeue() == "B"
    assert q.dequeue() == "C"
    assert q.size() == 0
    assert q.head is None
    assert q.tail is None
