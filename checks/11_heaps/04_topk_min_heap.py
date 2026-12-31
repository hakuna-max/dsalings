"""Layer 2 check for l11_04_topk_min_heap."""

from __future__ import annotations

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.stream_top_k
    assert fn([], 3) == []
    assert fn([5, 1, 9], 0) == []
    assert fn([5, 1, 9], -2) == []
    assert fn([5, 1, 9], 10) == [9, 5, 1]
    assert fn((x for x in [4, 4, 4, 2, 9, 9]), 3) == [9, 9, 4]

    # Streaming generator with 5000 TrackedInts, k = 10 -> deterministic O(n log k) budget
    n, k = 5000, 10
    raw = [(i * 197 + 13) % 10007 for i in range(n)]
    exp = sorted(raw, reverse=True)[:k]
    counter = ComparisonCounter()
    gen = (TrackedInt(v, counter) for v in raw)
    got = [int(x) for x in fn(gen, k)]
    if got != exp:
        raise CheckFailure(
            f"流式 Top-{k} 返回 {got}，期望降序 {exp}",
            "请维护容量 k 的最小堆，并逆序弹出返回。",
        )
    budget = 8 * n
    if counter.comparisons > budget:
        raise CheckFailure(
            f"比较次数 {counter.comparisons} 超出 O(n log k) 预算 {budget}",
            "请维护容量为 k 的最小堆，而非把全部元素压入堆或排序。",
        )
