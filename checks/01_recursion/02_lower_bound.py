"""Layer 2 check for l01_02_lower_bound."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def _ref_lower_bound(nums: list[int], target: int) -> int:
    for i, v in enumerate(nums):
        if v >= target:
            return i
    return len(nums)


def verify(mod, _target_path) -> None:
    fn = mod.lower_bound
    cases = [
        ([], 0),
        ([5], 4),
        ([5], 5),
        ([5], 6),
        ([2, 2, 2, 2], 2),
        ([2, 2, 2, 2], 1),
        ([2, 2, 2, 2], 3),
        ([1, 1, 3, 3, 3, 7, 9, 9], 3),
        ([1, 1, 3, 3, 3, 7, 9, 9], 6),
        ([1, 1, 3, 3, 3, 7, 9, 9], 9),
        ([1, 1, 3, 3, 3, 7, 9, 9], 10),
    ]
    for arr, tgt in cases:
        got = fn(arr, tgt)
        exp = _ref_lower_bound(arr, tgt)
        if got != exp:
            raise CheckFailure(
                f"lower_bound({arr}, {tgt}) 返回 {got}，期望 {exp}",
                "提示：遇到 nums[mid] >= target 时应继续向左收缩（hi = mid），而非直接返回。",
            )

    n = 1024
    counter = ComparisonCounter()
    budget = 2 * math.ceil(math.log2(n + 1)) + 2
    tracked = [TrackedInt(i // 4, counter) for i in range(n)]
    for tgt_val in (0, 100, 255, -1, 300):
        counter.reset()
        got = fn(tracked, TrackedInt(tgt_val, counter))
        exp = _ref_lower_bound([i // 4 for i in range(n)], tgt_val)
        if got != exp:
            raise CheckFailure(f"大规模重复元素测试 target={tgt_val} 返回 {got}，期望 {exp}")
        if counter.comparisons > budget:
            raise CheckFailure(
                f"比较次数超出 O(log n) 预算：实际 {counter.comparisons} 次，上限 {budget} 次",
                "请保持每轮二分减半区间。",
            )
