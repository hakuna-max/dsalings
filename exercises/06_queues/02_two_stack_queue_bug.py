"""[改错] L06 · 修复双栈队列提前倾倒破坏 FIFO 顺序

讲次：L06 · 教材：4.3.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b27-two-stack-queue-amortized

要求：
- TwoStackQueue：仅用两个 LIFO 列表栈（_in_stack、_out_stack）实现 FIFO 队列。
- enqueue / dequeue / peek 均须满足摊还 O(1)（势能 Phi = 2 * |_in_stack|）。
- 禁止使用 collections.deque / .pop(0) / del x[0]。
"""


class TwoStackQueue:
    def __init__(self) -> None:
        self._in_stack: list = []
        self._out_stack: list = []

    def __len__(self) -> int:
        return len(self._in_stack) + len(self._out_stack)

    def _transfer(self) -> None:
        # TODO: 未检查 _out_stack 是否为空，会提前倾倒并打乱 FIFO 顺序！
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
