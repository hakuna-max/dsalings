"""[填空] L01 · 补全首个 >= target 的下界二分

讲次：L01 · 教材：1.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/a04-binary-search-and-loop-invariant

要求：
- nums 为升序排列（可能含重复元素）的 0-based 数组。
- 返回第一个满足 nums[i] >= target 的下标 i；若所有元素都 < target，返回 len(nums)。
- 时间复杂度 O(log n)，禁止导入 bisect。
"""


def lower_bound(nums: list[int], target: int) -> int:
    # TODO: 使用左闭右开区间 [lo, hi) 维护循环不变式
    raise NotImplementedError("请补全 lower_bound 函数")


if __name__ == "__main__":
    assert lower_bound([], 1) == 0
    assert lower_bound([1, 2, 2, 2, 5], 2) == 1
    assert lower_bound([1, 2, 2, 2, 5], 3) == 4
    assert lower_bound([1, 2, 2, 2, 5], 0) == 0
    assert lower_bound([1, 2, 2, 2, 5], 9) == 5
    print("示例断言通过。")
