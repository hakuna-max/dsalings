"""Layer 2 check for quiz_a_foundations."""

from __future__ import annotations

import math

from checks._lib.counters import CallTracker, ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def _is_peak(arr: list[int], idx: int) -> bool:
    if not (0 <= idx < len(arr)):
        return False
    left_ok = idx == 0 or arr[idx] > arr[idx - 1]
    right_ok = idx == len(arr) - 1 or arr[idx] > arr[idx + 1]
    return left_ok and right_ok


def verify(mod, _target_path) -> None:
    peak_fn = mod.find_peak_index
    for arr in (
        [42],
        [1, 2],
        [2, 1],
        [1, 2, 3, 4, 5],
        [5, 4, 3, 2, 1],
        [1, 3, 2, 4, 1],
        [1, 2, 1, 3, 5, 6, 4],
    ):
        idx = peak_fn(arr)
        if not _is_peak(arr, idx):
            raise CheckFailure(
                f"find_peak_index({arr}) 返回下标 {idx}，不是局部峰值",
                "请检查 while lo < hi 与 nums[mid] < nums[mid + 1] 的收缩方向。",
            )

    n = 1024
    counter = ComparisonCounter()
    budget = 2 * math.ceil(math.log2(n + 1)) + 4
    raw = list(range(n))
    tracked = [TrackedInt(v, counter) for v in raw]
    counter.reset()
    idx = peak_fn(tracked)
    if not _is_peak(raw, idx):
        raise CheckFailure(f"大规模单调递增数组返回值 {idx} 不是峰值（应为 {n - 1}）")
    if counter.comparisons > budget:
        raise CheckFailure(
            f"find_peak_index 比较次数 {counter.comparisons} 超出 O(log n) 预算 {budget}",
            "请使用二分法而非线性扫描。",
        )

    with CallTracker(mod, "climb_stairs_memo") as ct:
        got = mod.climb_stairs_memo(25)
        if got != 121393:
            raise CheckFailure(f"climb_stairs_memo(25) 返回 {got}，期望 121393")
        if ct.calls > 51:
            raise CheckFailure(
                f"climb_stairs_memo(25) 调用了 {ct.calls} 次（上限 51 次）",
                "请确保在递归过程中复用并透传 memo 字典。",
            )
