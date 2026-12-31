"""参考解：L01 · 下界二分（lower_bound）

循环不变式：采用左闭右开区间 [lo, hi)，保证
  nums[0..lo-1] 严格小于 target，nums[hi..n-1] 大于等于 target。
时间复杂度：O(log n)；额外空间复杂度：O(1)。
"""


def lower_bound(nums: list[int], target: int) -> int:
    lo = 0
    hi = len(nums)
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return lo


if __name__ == "__main__":
    assert lower_bound([], 1) == 0
    assert lower_bound([1, 2, 2, 2, 5], 2) == 1
    assert lower_bound([1, 2, 2, 2, 5], 3) == 4
    assert lower_bound([1, 2, 2, 2, 5], 0) == 0
    assert lower_bound([1, 2, 2, 2, 5], 9) == 5
    print("示例断言通过！")
