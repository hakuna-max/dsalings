"""Layer 2 check for l12_04_quicksort_3way_dups."""

from __future__ import annotations

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.quicksort_3way
    for sample in (
        [],
        [1],
        [5, 5, 5, 5, 5],
        list(range(100)),
        list(range(100, 0, -1)),
        [3, 1, 4, 1, 5, 9, 2, 6, 5, 3, 5],
    ):
        arr = list(sample)
        fn(arr)
        if arr != sorted(sample):
            raise CheckFailure(f"排序结果错误：sample={sample[:10]} -> {arr[:10]}")

    # High-duplicate stress test: n = 1000 with only 3 distinct values {0, 1, 2}
    n = 1000
    raw = [(i * 37 + 11) % 3 for i in range(n)]
    counter = ComparisonCounter()
    tracked = [TrackedInt(v, counter) for v in raw]
    fn(tracked)
    if [int(x) for x in tracked] != sorted(raw):
        raise CheckFailure("高重复键测试排序结果错误")
    budget = 8 * n
    if counter.comparisons > budget:
        raise CheckFailure(
            f"高重复键（3 种取值，n={n}）比较次数 {counter.comparisons} 超出 O(n) 预算 {budget}",
            "请使用荷兰国旗三路划分（< / == / >），避免重复键反复参与递归。",
        )

    # All-identical test: must finish in <= 2n comparisons
    c_eq = ComparisonCounter()
    all_same = [TrackedInt(7, c_eq) for _ in range(n)]
    fn(all_same)
    if c_eq.comparisons > 2 * n + 4:
        raise CheckFailure(f"全等数组比较次数 {c_eq.comparisons} 过高（上限 {2 * n + 4}）")
