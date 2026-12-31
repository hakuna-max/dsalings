"""[改错] L06 · 修复单调双端队列未剔除过期队首下标

讲次：L06 · 教材：4.3.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/b29-monotonic-deque-sliding-window

要求：
- sliding_window_max(nums, k)：返回长度为 k 的每个连续滑动窗口的最大值列表。
- 若 nums 为空或 k <= 0 返回 []；若 k > len(nums) 抛出 ValueError。
- 维持 O(n) 单调双端队列实现。
"""

from collections import deque


def sliding_window_max(nums: list, k: int) -> list:
    if not nums or k <= 0:
        return []
    if k > len(nums):
        raise ValueError("k 不能大于数组长度")
    dq: deque[int] = deque()  # 存储下标，对应值从队首到队尾递减
    result: list = []
    for i, val in enumerate(nums):
        # TODO: 缺少剔除过期队首下标（<= i - k）的步骤！
        while dq and nums[dq[-1]] <= val:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


if __name__ == "__main__":
    assert sliding_window_max([9, 7, 5, 3, 1], 3) == [9, 7, 5]
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    print("示例断言通过！")
