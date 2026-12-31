"""参考解：L01 · 闭区间二分查找

循环不变式：若 target 存在于 nums 中，则其下标必落在闭区间 [lo, hi] 内。
时间复杂度：O(log n)；额外空间复杂度：O(1)。
"""


def binary_search(nums: list[int], target: int) -> int:
    lo = 0
    hi = len(nums) - 1
    while lo <= hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1


if __name__ == "__main__":
    assert binary_search([], 5) == -1
    assert binary_search([7], 7) == 0
    assert binary_search([7], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    print("示例断言通过。")
