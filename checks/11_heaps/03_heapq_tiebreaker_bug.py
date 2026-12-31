"""Layer 2 check for l11_03_heapq_tiebreaker_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    pq = mod.MaxPriorityTaskQueue()
    try:
        pq.pop()
        raise CheckFailure("空队列 pop() 应抛出 IndexError")
    except IndexError:
        pass

    tasks = [
        (3, {"name": "t1"}),
        (10, {"name": "t2"}),
        (3, {"name": "t3"}),
        (10, {"name": "t4"}),
        (-2, {"name": "t5"}),
        (3, {"name": "t6"}),
        (10, {"name": "t7"}),
    ]
    for prio, payload in tasks:
        pq.push(prio, payload)
    assert len(pq) == len(tasks)

    got = [pq.pop()["name"] for _ in range(len(tasks))]
    exp = ["t2", "t4", "t7", "t1", "t3", "t6", "t5"]
    if got != exp:
        raise CheckFailure(
            f"弹出顺序为 {got}，期望 {exp}",
            "请压入 (-priority, seq, payload)：取负模拟最大堆，递增序号保证 FIFO 且避免比较 dict。",
        )
