"""Layer 2 check for l06_02_two_stack_queue_bug."""

from __future__ import annotations

from collections import deque

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    q = mod.TwoStackQueue()
    try:
        q.dequeue()
        raise CheckFailure("空队列 dequeue() 应抛出 IndexError")
    except IndexError:
        pass
    try:
        q.peek()
        raise CheckFailure("空队列 peek() 应抛出 IndexError")
    except IndexError:
        pass

    # Interleaved enqueue/dequeue pattern
    ref: deque[int] = deque()
    for i in range(1000):
        q.enqueue(i)
        ref.append(i)
        if i % 2 == 0:
            assert q.peek() == ref[0]
            got = q.dequeue()
            exp = ref.popleft()
            if got != exp:
                raise CheckFailure(
                    f"第 {i} 轮出队返回 {got}，期望 {exp}",
                    "仅当 _out_stack 为空时才可将 _in_stack 全部转移至 _out_stack。",
                )
        if len(q) != len(ref):
            raise CheckFailure("len(q) 不一致")

    while ref:
        got = q.dequeue()
        exp = ref.popleft()
        if got != exp:
            raise CheckFailure(f"排空阶段返回 {got}，期望 {exp}")
