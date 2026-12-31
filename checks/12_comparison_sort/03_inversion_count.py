"""Layer 2 check for l12_03_inversion_count."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def _brute_inv(arr: list[int]) -> int:
    cnt = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                cnt += 1
    return cnt


def verify(mod, _target_path) -> None:
    fn = mod.count_inversions
    for sample in ([], [7], [2, 2, 2], [1, 3, 2, 3, 1], [5, 4, 3, 2, 1]):
        backup = list(sample)
        got = fn(sample)
        if sample != backup:
            raise CheckFailure("count_inversions 不得修改传入的原列表 arr")
        exp = _brute_inv(backup)
        if got != exp:
            raise CheckFailure(
                f"count_inversions({backup}) 返回 {got}，期望 {exp}",
                "提示：相等元素不构成逆序对；右半出列时累加 len(left) - i。",
            )

    n = 512
    raw = [(i * 97 + 19) % 100 for i in range(n)]
    exp = _brute_inv(raw)
    counter = ComparisonCounter()
    tracked = [TrackedInt(v, counter) for v in raw]
    got = fn(tracked)
    if got != exp:
        raise CheckFailure(f"大规模测试逆序对返回 {got}，期望 {exp}")
    budget = 2 * n * math.ceil(math.log2(n)) + 2 * n
    if counter.comparisons > budget:
        raise CheckFailure(
            f"比较次数 {counter.comparisons} 超出 Theta(n log n) 预算 {budget}",
            "请使用归并排序分治计数，而非 O(n^2) 双重循环。",
        )
