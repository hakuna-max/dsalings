"""Layer 2 check for l12_02_mergesort_stability_bug."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedRecord
from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_stable_sorted


def verify(mod, _target_path) -> None:
    fn = mod.merge_sort
    assert fn([]) == []

    n = 512
    raw = [(i * 53 + 7) % 17 for i in range(n)]  # heavy duplicate keys to stress stability
    counter = ComparisonCounter()
    orig = [TrackedRecord(k, idx, counter) for idx, k in enumerate(raw)]
    res = fn(list(orig))
    assert_stable_sorted(orig, res, context="merge-sort-512")

    budget = n * math.ceil(math.log2(n)) + n
    if counter.comparisons > budget:
        raise CheckFailure(
            f"归并排序比较次数 {counter.comparisons} 超出 O(n log n) 预算 {budget}",
        )
