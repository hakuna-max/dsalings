"""Layer 2 check for l12_05_heapsort_inplace."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.heapsort
    for sample in ([], [42], [2, 1], [1, 2], [5, 5, 5], [9, 1, 8, 2, 7, 3, 6, 4]):
        arr = list(sample)
        fn(arr)
        if arr != sorted(sample):
            raise CheckFailure(
                f"heapsort({sample}) 结果为 {arr}，期望 {sorted(sample)}",
                "换尾后应将下沉范围缩小为 [0, end)，不可再碰触已归位的 arr[end]。",
            )

    n = 512
    raw = [(i * 131 + 29) % 499 for i in range(n)]
    counter = ComparisonCounter()
    tracked = [TrackedInt(v, counter) for v in raw]
    fn(tracked)
    if [int(x) for x in tracked] != sorted(raw):
        raise CheckFailure("大规模原地堆排序结果错误")
    budget = 3 * n * math.ceil(math.log2(n)) + 4 * n
    if counter.comparisons > budget:
        raise CheckFailure(f"比较次数 {counter.comparisons} 超出 O(n log n) 预算 {budget}")
