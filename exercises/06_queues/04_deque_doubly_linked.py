"""[填空] L06 · 补全双哨兵双向链表实现双端队列

讲次：L06 · 教材：4.3.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b28-deque-adt-and-block-structure

要求：
- 基于永久头哨兵 _head 与永久尾哨兵 _tail 实现 LinkedDeque，所有操作严格 O(1)：
  append_left / append_right / pop_left / pop_right / peek_left / peek_right / __len__。
- 空队列 pop / peek 均抛出 IndexError。
- 禁止使用 collections.deque / .pop(0) / del x[0]。
- 请保留 _head、_tail 属性以便校验器审计双向指针完整性。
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
        # TODO: 在 pred 与 succ 之间插入新节点并更新 4 条指针与 _size
        raise NotImplementedError("请补全 _insert_between")

    def _unlink(self, node: _DNode):
        # TODO: 摘除 node，维护 pred/succ 双向一致并更新 _size
        raise NotImplementedError("请补全 _unlink")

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
    print("示例断言通过。")
