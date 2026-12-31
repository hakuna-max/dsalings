"""Layer 2 check for l01_01_binary_search_bug."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.binary_search
    assert fn([], 0) == -1
    assert fn([42], 42) == 0
    assert fn([42], 41) == -1
    assert fn([42], 43) == -1

    # Verify every position and gaps in small even/odd arrays
    for n in (2, 3, 4, 5, 8, 15):
        arr = [i * 2 for i in range(n)]
        for i, val in enumerate(arr):
            got = fn(arr, val)
            if got != i:
                raise CheckFailure(
                    f"binary_search({arr}, {val}) 返回 {got}，期望 {i}",
                    "请检查 lo <= hi 与 hi = mid - 1 / lo = mid + 1 的闭区间维护。",
                )
        for miss in (-1, 1, 2 * n - 1, 2 * n):
            got = fn(arr, miss)
            if got != -1:
                raise CheckFailure(f"查找不存在的值 {miss} 时返回 {got}，期望 -1")

    # Deterministic comparison budget on n = 1024
    n = 1024
    counter = ComparisonCounter()
    budget = 2 * math.ceil(math.log2(n + 1)) + 2
    tracked = [TrackedInt(i * 3, counter) for i in range(n)]
    for target_val in (0, 3 * 511, 3 * 1023, -5, 3 * 1024):
        counter.reset()
        got = fn(tracked, TrackedInt(target_val, counter))
        expected = target_val // 3 if target_val >= 0 and target_val % 3 == 0 and target_val < 3 * n else -1
        if got != expected:
            raise CheckFailure(f"大规模测试 target={target_val} 返回 {got}，期望 {expected}")
        if counter.comparisons > budget:
            raise CheckFailure(
                f"比较次数超出 O(log n) 预算：实际 {counter.comparisons} 次，上限 {budget} 次",
                "请确保使用二分折半而非线性扫描。",
            )
