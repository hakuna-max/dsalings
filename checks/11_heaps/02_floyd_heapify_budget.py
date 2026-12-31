"""Layer 2 check for l11_02_floyd_heapify_budget."""

from __future__ import annotations

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_max_heap


def verify(mod, _target_path) -> None:
    fn = mod.floyd_heapify_max
    for sample in ([], [1], [1, 2], [1, 2, 3, 4, 5, 6], [5, 5, 5, 1, 9, 2]):
        arr = list(sample)
        fn(arr)
        assert_max_heap(arr, f"sample={sample}")
        if sorted(arr) != sorted(sample):
            raise CheckFailure("建堆过程丢失或篡改了原有元素")

    # Deterministic O(n) comparison budget on worst-case ascending input (n = 1024)
    n = 1024
    counter = ComparisonCounter()
    tracked = [TrackedInt(i, counter) for i in range(n)]
    fn(tracked)
    comps = counter.comparisons  # Record before assert_max_heap touches TrackedInts!
    assert_max_heap(tracked, "ascending-1024")
    if sorted(int(x) for x in tracked) != list(range(n)):
        raise CheckFailure("大规模建堆丢失或篡改了元素")
    budget = 2 * n
    if comps > budget:
        raise CheckFailure(
            f"建堆比较次数 {comps} 超出 Floyd O(n) 预算 {budget}",
            "逐个上浮（Sift-Up）在升序输入上为 Theta(n log n)；请从 n // 2 - 1 倒序下沉（Sift-Down）。",
        )
