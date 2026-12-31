"""参考解：L06 · 0-based 循环队列（size 计数法）

队尾下标 tail = (head + size) % capacity；出队推进 head = (head + 1) % capacity。
所有操作严格 O(1) 时间；空间复杂度 O(capacity)。
"""


class CircularQueue:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity 必须为正整数")
        self._capacity = capacity
        self._data: list = [None] * capacity
        self._head = 0
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def is_empty(self) -> bool:
        return self._size == 0

    def is_full(self) -> bool:
        return self._size == self._capacity

    def enqueue(self, value) -> None:
        if self.is_full():
            raise OverflowError("CircularQueue 已满")
        tail = (self._head + self._size) % self._capacity
        self._data[tail] = value
        self._size += 1

    def dequeue(self):
        if self.is_empty():
            raise IndexError("dequeue from empty CircularQueue")
        val = self._data[self._head]
        self._data[self._head] = None
        self._head = (self._head + 1) % self._capacity
        self._size -= 1
        return val

    def peek(self):
        if self.is_empty():
            raise IndexError("peek from empty CircularQueue")
        return self._data[self._head]


if __name__ == "__main__":
    q = CircularQueue(3)
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    assert q.is_full()
    assert q.dequeue() == 10
    q.enqueue(40)
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [20, 30, 40]
    assert q.is_empty()
    print("示例断言通过！")
