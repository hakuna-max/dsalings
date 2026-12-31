"""[填空] L06 · 补全 0-based 循环队列取模回绕

讲次：L06 · 教材：4.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/b26-circular-queue-modulo-wrap

要求：
补全定长循环队列 CircularQueue(capacity)（使用 0-based 下标与 _size 计数法消除空满歧义）：
- enqueue(value)：队满抛出 OverflowError；否则写入队尾并更新 _size。
- dequeue()：队空抛出 IndexError；否则取出队首、槽位置 None、推进 _head 与 _size。
- peek()：队空抛出 IndexError；否则返回队首元素。
- is_empty() / is_full() / __len__()：均严格 O(1)。
- 禁止使用 collections.deque / .pop(0) / del x[0]。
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
        # TODO: 判满后用取模计算队尾下标并写入
        raise NotImplementedError("请补全 enqueue")

    def dequeue(self):
        # TODO: 判空后取出队首、置 None 并取模推进 _head
        raise NotImplementedError("请补全 dequeue")

    def peek(self):
        # TODO: 判空后返回 _data[_head]
        raise NotImplementedError("请补全 peek")


if __name__ == "__main__":
    q = CircularQueue(3)
    q.enqueue(10)
    q.enqueue(20)
    q.enqueue(30)
    assert q.is_full()
    assert q.dequeue() == 10
    q.enqueue(40)  # 回绕到下标 0
    assert [q.dequeue(), q.dequeue(), q.dequeue()] == [20, 30, 40]
    assert q.is_empty()
    print("示例断言通过。")
