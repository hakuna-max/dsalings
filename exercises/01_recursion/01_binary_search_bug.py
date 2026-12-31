"""[改错] L01 · 修复闭区间二分查找边界 Bug

讲次：L01 · 教材：1.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/a04-binary-search-and-loop-invariant

要求：
- nums 为升序排列的 0-based 数组。
- 在闭区间 [lo, hi] 上查找 target，找到返回其下标，否则返回 -1。
- 时间复杂度 O(log n)，禁止导入 bisect。
"""


def binary_search(nums: list[int], target: int) -> int:
    lo = 0
    hi = len(nums) - 1
    # TODO: 下面的循环条件与边界更新存在经典 Bug，请修复。
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] == target:
            return mid
        elif nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid
    return -1


if __name__ == "__main__":
    assert binary_search([], 5) == -1
    assert binary_search([7], 7) == 0
    assert binary_search([7], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    print("示例断言通过！")
