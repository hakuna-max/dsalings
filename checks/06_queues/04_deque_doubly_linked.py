"""Layer 2 check for l06_04_deque_doubly_linked."""

from __future__ import annotations

from collections import deque

from checks._lib.diagnostics import CheckFailure


def _audit(dq, expected_len: int) -> None:
    curr = dq._head
    count = 0
    limit = expected_len + 5
    while curr is not dq._tail:
        nxt = curr.next
        if nxt is None or nxt.prev is not curr:
            raise CheckFailure("双向链表 prev/next 指针不一致")
        curr = nxt
        count += 1
        if count > limit:
            raise CheckFailure("双向链表疑似存在环路或长度越界")
    if count - 1 != expected_len or len(dq) != expected_len:
        raise CheckFailure(f"节点计数不一致：链表 {count - 1}，len={len(dq)}，期望 {expected_len}")


def verify(mod, _target_path) -> None:
    dut = mod.LinkedDeque()
    for name in ("pop_left", "pop_right", "peek_left", "peek_right"):
        try:
            getattr(dut, name)()
            raise CheckFailure(f"空队列 {name}() 应抛出 IndexError")
        except IndexError:
            pass

    ref: deque[int] = deque()
    for i in range(5000):
        op = i % 6
        if op in (0, 1):
            dut.append_left(i)
            ref.appendleft(i)
        elif op in (2, 3):
            dut.append_right(i)
            ref.append(i)
        elif op == 4 and ref:
            assert dut.peek_left() == ref[0]
            assert dut.pop_left() == ref.popleft()
        elif ref:
            assert dut.peek_right() == ref[-1]
            assert dut.pop_right() == ref.pop()
    _audit(dut, len(ref))

    while ref:
        assert dut.pop_left() == ref.popleft()
    _audit(dut, 0)
