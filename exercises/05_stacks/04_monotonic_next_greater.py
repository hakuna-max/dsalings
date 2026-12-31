"""[填空] L05 · 补全单调递减栈求右侧首个更大元素

讲次：L05 · 教材：4.2.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b23-monotonic-stack-pattern

要求：
- next_greater_elements(nums)：返回一个与 nums 等长的列表 ans，
  其中 ans[i] 为 nums[i] 右侧第一个严格大于 nums[i] 的元素值；若不存在则为 -1。
- 必须使用单调栈在摊还 O(n) 时间内完成（校验器会检查比较次数预算）。
"""


def next_greater_elements(nums: list) -> list:
    # TODO: 维护存下标的单调非递增栈，遇更大元素时弹栈结算
    raise NotImplementedError("请补全 next_greater_elements")


if __name__ == "__main__":
    assert next_greater_elements([2, 1, 2, 4, 3]) == [4, 2, 4, -1, -1]
    assert next_greater_elements([5, 4, 3]) == [-1, -1, -1]
    assert next_greater_elements([]) == []
    print("示例断言通过。")
