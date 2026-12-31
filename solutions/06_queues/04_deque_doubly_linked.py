"""参考解：L06 · 双哨兵双向链表实现双端队列（Deque）

永久头尾双哨兵消除全部空表与单节点边界分支。
全部双端增删查操作严格 O(1) 时间；空间复杂度 O(n)。
"""

from __future__ import annotations


class _DNode:
    def __init__(self, val=None, prev: _DNode | None = None, next: _DNode | None = None) -> None:
        self.val = val
        self.prev = prev
        self.next = next


class LinkedDeque:
    def __init__(self) -> None:
        self._head = _DNode()
        self._tail = _DNode()
        self._head.next = self._tail
        self._tail.prev = self._head
        self._size = 0

    def __len__(self) -> int:
        return self._size

    def _insert_between(self, val, pred: _DNode, succ: _DNode) -> None:
        node = _DNode(val, prev=pred, next=succ)
        pred.next = node
        succ.prev = node
        self._size += 1

    def _unlink(self, node: _DNode):
        pred = node.prev
        succ = node.next
        assert pred is not None and succ is not None
        pred.next = succ
        succ.prev = pred
        node.prev = None
        node.next = None
        self._size -= 1
        return node.val

    def append_left(self, val) -> None:
        self._insert_between(val, self._head, self._head.next)  # type: ignore[arg-type]

    def append_right(self, val) -> None:
        self._insert_between(val, self._tail.prev, self._tail)  # type: ignore[arg-type]

    def pop_left(self):
        if self._size == 0:
            raise IndexError("pop_left from empty LinkedDeque")
        return self._unlink(self._head.next)  # type: ignore[arg-type]

    def pop_right(self):
        if self._size == 0:
            raise IndexError("pop_right from empty LinkedDeque")
        return self._unlink(self._tail.prev)  # type: ignore[arg-type]

    def peek_left(self):
        if self._size == 0:
            raise IndexError("peek_left from empty LinkedDeque")
        return self._head.next.val  # type: ignore[union-attr]

    def peek_right(self):
        if self._size == 0:
            raise IndexError("peek_right from empty LinkedDeque")
        return self._tail.prev.val  # type: ignore[union-attr]


if __name__ == "__main__":
    dq = LinkedDeque()
    dq.append_right(2)
    dq.append_left(1)
    dq.append_right(3)
    assert [dq.pop_left(), dq.pop_right(), dq.pop_left()] == [1, 3, 2]
    assert len(dq) == 0
    print("示例断言通过！")
