"""Layer 2 check for l03_04_list_head_pop_trap."""

from __future__ import annotations

import time

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.drain_and_filter

    # Edge cases
    empty: list[int] = []
    assert fn(empty, lambda x: True) == [] and empty == []

    data = [5, -1, 0, 8, -3, 12]
    res = fn(data, lambda x: x > 0)
    if res != [5, 8, 12]:
        raise CheckFailure(f"筛选结果错误：{res}，期望 [5, 8, 12]")
    if data != []:
        raise CheckFailure("原列表 items 未被清空，请调用 items.clear()")

    # Linear-scale check on n = 20000
    n = 20000
    big = list(range(n))
    t0 = time.monotonic()
    out = fn(big, lambda x: x % 3 == 0)
    elapsed = time.monotonic() - t0
    if len(out) != (n + 2) // 3 or out[:3] != [0, 3, 6]:
        raise CheckFailure("大规模筛选结果错误")
    if big != []:
        raise CheckFailure("大规模筛选后原列表未被清空")
    if elapsed > 0.5:
        raise CheckFailure(
            f"n={n} 执行耗时 {elapsed:.3f}s，疑似仍存在 O(n^2) 头部删除/移位",
            "请单趟顺序遍历 items 后调用 items.clear()。",
        )
