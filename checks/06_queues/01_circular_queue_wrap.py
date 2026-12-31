"""Layer 2 check for l06_01_circular_queue_wrap."""

from __future__ import annotations

from collections import deque

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    q = mod.CircularQueue(4)
    assert q.is_empty() and not q.is_full() and len(q) == 0

    for method_name in ("dequeue", "peek"):
        try:
            getattr(q, method_name)()
            raise CheckFailure(f"空队列 {method_name}() 应抛出 IndexError")
        except IndexError:
            pass

    for i in range(4):
        q.enqueue(i)
    assert q.is_full() and len(q) == 4
    try:
        q.enqueue(999)
        raise CheckFailure("满队列 enqueue() 应抛出 OverflowError")
    except OverflowError:
        pass

    # Verify wrap-around over many cycles against reference deque
    cap = 5
    dut = mod.CircularQueue(cap)
    ref: deque[int] = deque()
    for step in range(500):
        if len(ref) == cap or (step % 3 == 1 and ref):
            got = dut.dequeue()
            exp = ref.popleft()
            if got != exp:
                raise CheckFailure(f"第 {step} 步回绕后 dequeue 返回 {got}，期望 {exp}")
        else:
            dut.enqueue(step)
            ref.append(step)
        if len(dut) != len(ref):
            raise CheckFailure("len(queue) 与实际元素数不一致")
        if ref and dut.peek() != ref[0]:
            raise CheckFailure("peek() 与队首元素不一致")
