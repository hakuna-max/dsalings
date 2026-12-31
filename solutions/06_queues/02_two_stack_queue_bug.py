"""参考解：L06 · 双栈实现 FIFO 队列

势能法 Phi = 2 * |S_in|：仅当 _out_stack 为空时一次性倾倒 _in_stack。
每个元素最多进/出各栈一次，故 enqueue / dequeue / peek 摊还复杂度均为 O(1)。
"""


class TwoStackQueue:
    def __init__(self) -> None:
        self._in_stack: list = []
        self._out_stack: list = []

    def __len__(self) -> int:
        return len(self._in_stack) + len(self._out_stack)

    def _transfer(self) -> None:
        if not self._out_stack:
            while self._in_stack:
                self._out_stack.append(self._in_stack.pop())

    def enqueue(self, value) -> None:
        self._in_stack.append(value)

    def dequeue(self):
        if len(self) == 0:
            raise IndexError("dequeue from empty TwoStackQueue")
        self._transfer()
        return self._out_stack.pop()

    def peek(self):
        if len(self) == 0:
            raise IndexError("peek from empty TwoStackQueue")
        self._transfer()
        return self._out_stack[-1]


if __name__ == "__main__":
    q = TwoStackQueue()
    q.enqueue(1)
    q.enqueue(2)
    assert q.dequeue() == 1
    q.enqueue(3)
    assert q.dequeue() == 2
    assert q.dequeue() == 3
    print("示例断言通过！")
