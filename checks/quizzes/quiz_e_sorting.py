"""Layer 2 check for quiz_e_sorting."""

from __future__ import annotations

import math

from checks._lib.counters import ComparisonCounter, TrackedInt, TrackedRecord
from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_stable_sorted


def _brute_inv(arr: list[int]) -> int:
    inv = 0
    for i in range(len(arr)):
        for j in range(i + 1, len(arr)):
            if arr[i] > arr[j]:
                inv += 1
    return inv


def verify(mod, _target_path) -> None:
    n = 512
    raw = [(i * 71 + 17) % 23 for i in range(n)]

    # 1. Stable sort + comparison budget
    c1 = ComparisonCounter()
    orig = [TrackedRecord(k, idx, c1) for idx, k in enumerate(raw)]
    res = mod.stable_sort_trades(list(orig))
    assert_stable_sorted(orig, res, context="stable_sort_trades")
    budget = 2 * n * math.ceil(math.log2(n)) + 2 * n
    if c1.comparisons > budget:
        raise CheckFailure(f"stable_sort_trades 比较次数 {c1.comparisons} 超出预算 {budget}")

    # 2. Inversion count + non-mutation + comparison budget
    c2 = ComparisonCounter()
    tracked_ts = [TrackedInt(v, c2) for v in raw]
    snapshot = [int(x) for x in tracked_ts]
    got_inv = mod.count_out_of_order_pairs(tracked_ts)
    if [int(x) for x in tracked_ts] != snapshot:
        raise CheckFailure("count_out_of_order_pairs 不得修改原列表")
    exp_inv = _brute_inv(raw)
    if got_inv != exp_inv:
        raise CheckFailure(f"count_out_of_order_pairs 返回 {got_inv}，期望 {exp_inv}")
    if c2.comparisons > budget:
        raise CheckFailure(f"count_out_of_order_pairs 比较次数 {c2.comparisons} 超出预算 {budget}")
