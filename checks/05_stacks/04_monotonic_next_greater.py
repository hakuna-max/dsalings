"""Layer 2 check for l05_04_monotonic_next_greater."""

from __future__ import annotations

from checks._lib.counters import ComparisonCounter, TrackedInt
from checks._lib.diagnostics import CheckFailure


def _ref_nge(nums: list[int]) -> list[int]:
    ans = [-1] * len(nums)
    st: list[int] = []
    for i, v in enumerate(nums):
        while st and v > nums[st[-1]]:
            ans[st.pop()] = v
        st.append(i)
    return ans


def verify(mod, _target_path) -> None:
    fn = mod.next_greater_elements
    cases = [
        [],
        [7],
        [3, 3, 3],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [2, 1, 2, 4, 3, 3, 5],
        [-5, -2, -2, -10, 0],
    ]
    for arr in cases:
        got = [int(x) for x in fn(arr)]
        exp = _ref_nge(arr)
        if got != exp:
            raise CheckFailure(
                f"next_greater_elements({arr}) 返回 {got}，期望 {exp}",
                "提示：严格大于条件为 nums[i] > nums[stack[-1]]；相等元素应保留在栈中等待更大值。",
            )

    # Deterministic O(n) comparison budget on n = 2000
    n = 2000
    raw = [(i * 37) % 500 for i in range(n)]
    exp = _ref_nge(raw)
    counter = ComparisonCounter()
    tracked = [TrackedInt(v, counter) for v in raw]
    got = [int(x) for x in fn(tracked)]
    if got != exp:
        raise CheckFailure("大规模测试返回值不正确")
    budget = 4 * n + 4
    if counter.comparisons > budget:
        raise CheckFailure(
            f"比较次数 {counter.comparisons} 超出 O(n) 预算 {budget}",
            "疑似使用了双重循环 O(n^2) 扫描，请改为单调栈。",
        )
