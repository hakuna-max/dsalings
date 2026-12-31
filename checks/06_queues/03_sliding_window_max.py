"""Layer 2 check for l06_03_sliding_window_max."""

from __future__ import annotations

from collections import deque

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def _ref_swm(nums: list[int], k: int) -> list[int]:
    dq: deque[int] = deque()
    out: list[int] = []
    for i, v in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= v:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            out.append(nums[dq[0]])
    return out


def verify(mod, _target_path) -> None:
    fn = mod.sliding_window_max
    assert fn([], 3) == []
    assert fn([1, 2, 3], 0) == []
    cases = [
        ([5], 1),
        ([1, 3, 2, 5, 4], 1),
        ([1, 3, 2, 5, 4], 5),
        ([10, 9, 8, 7, 6, 5], 2),
        ([1, 3, -1, -3, 5, 3, 6, 7], 3),
        ([4, 4, 4, 2, 2, 1], 3),
    ]
    for arr, k in cases:
        got = [int(x) for x in fn(arr, k)]
        exp = _ref_swm(arr, k)
        if got != exp:
            raise CheckFailure(
                f"sliding_window_max({arr}, {k}) 返回 {got}，期望 {exp}",
                "请确保在每轮检查并弹出过期队首下标 dq[0] <= i - k。",
            )

    try:
        fn([1, 2], 3)
        raise CheckFailure("k > len(nums) 时应抛出 ValueError")
    except ValueError:
        pass

    # Deterministic O(n) comparison budget on n = 2000, k = 100
    n, k = 2000, 100
    raw = [(i * 73) % 401 - 200 for i in range(n)]
    exp = _ref_swm(raw, k)
    counter = ComparisonCounter()
    tracked = [TrackedInt(v, counter) for v in raw]
    got = [int(x) for x in fn(tracked, k)]
    if got != exp:
        raise CheckFailure("大规模滑窗返回值错误")
    budget = 4 * n + 4
    if counter.comparisons > budget:
        raise CheckFailure(
            f"比较次数 {counter.comparisons} 超出 O(n) 预算 {budget}",
            "请使用单调双端队列维护窗口最大值，避免每窗口重新扫描 O(nk)。",
        )
