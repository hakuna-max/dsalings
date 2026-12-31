"""Layer 2 check for l12_01_insertion_sort_inversions."""

from __future__ import annotations

from checks._lib.counters import ComparisonCounter, TrackedRecord
from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_stable_sorted


def _brute_inversions(vals: list[int]) -> int:
    inv = 0
    for i in range(len(vals)):
        for j in range(i + 1, len(vals)):
            if vals[i] > vals[j]:
                inv += 1
    return inv


def verify(mod, _target_path) -> None:
    fn = mod.insertion_sort_with_shifts
    for sample in ([], [5], [1, 2, 3, 4], [4, 3, 2, 1], [3, 1, 2, 1, 3, 0]):
        counter = ComparisonCounter()
        orig = [TrackedRecord(k, idx, counter) for idx, k in enumerate(sample)]
        arr = list(orig)
        shifts = fn(arr)
        assert_stable_sorted(orig, arr, context=f"sample={sample}")
        exp_inv = _brute_inversions(sample)
        if shifts != exp_inv:
            raise CheckFailure(
                f"sample={sample} 返回搬移次数 {shifts}，期望等于逆序对数 {exp_inv}",
                "请确保使用严格大于 arr[j] > key，并仅在实际搬移元素时 shifts += 1。",
            )

    # Nearly sorted n = 500 with 5 adjacent swaps -> I = 5, comparisons <= 2n
    n = 500
    raw = list(range(n))
    for pos in (10, 120, 250, 380, 490):
        raw[pos], raw[pos + 1] = raw[pos + 1], raw[pos]
    counter = ComparisonCounter()
    orig = [TrackedRecord(k, idx, counter) for idx, k in enumerate(raw)]
    arr = list(orig)
    shifts = fn(arr)
    assert_stable_sorted(orig, arr, context="nearly-sorted-500")
    if shifts != 5:
        raise CheckFailure(f"近有序数组（5 次相邻交换）搬移次数应为 5，实际为 {shifts}")
    if counter.comparisons > 2 * n:
        raise CheckFailure(f"近有序数组比较次数 {counter.comparisons} 超过 2n={2 * n}")
