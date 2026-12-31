"""参考解：L06 · 单调双端队列与滑动窗口最大值

队首维护窗口有效期（dq[0] > i - k），队尾维护数值严格递减不变量。
每个下标最多入队与出队各 1 次；时间复杂度 O(n)，空间复杂度 O(k)。
"""

from collections import deque


def sliding_window_max(nums: list, k: int) -> list:
    if not nums or k <= 0:
        return []
    if k > len(nums):
        raise ValueError("k 不能大于数组长度")
    dq: deque[int] = deque()
    result: list = []
    for i, val in enumerate(nums):
        while dq and dq[0] <= i - k:
            dq.popleft()
        while dq and nums[dq[-1]] <= val:
            dq.pop()
        dq.append(i)
        if i >= k - 1:
            result.append(nums[dq[0]])
    return result


if __name__ == "__main__":
    assert sliding_window_max([9, 7, 5, 3, 1], 3) == [9, 7, 5]
    assert sliding_window_max([1, 3, -1, -3, 5, 3, 6, 7], 3) == [3, 3, 5, 5, 6, 7]
    print("示例断言通过。")
