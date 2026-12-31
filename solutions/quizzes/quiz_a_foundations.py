"""参考解：模块 A 综合 Quiz（峰值二分 + 记忆化爬楼梯）

- find_peak_index：利用上升坡度必存在局部峰值的性质，每轮折半区间。O(log n) / O(1)。
- climb_stairs_memo：缓存重叠子问题。O(n) / O(n)。
"""


def find_peak_index(nums: list[int]) -> int:
    if not nums:
        raise ValueError("nums 不能为空")
    lo = 0
    hi = len(nums) - 1
    while lo < hi:
        mid = lo + (hi - lo) // 2
        if nums[mid] < nums[mid + 1]:
            lo = mid + 1
        else:
            hi = mid
    return lo


def climb_stairs_memo(n: int, memo: dict[int, int] | None = None) -> int:
    if n < 0:
        raise ValueError("n 必须为非负整数")
    if memo is None:
        memo = {}
    if n in memo:
        return memo[n]
    if n <= 1:
        memo[n] = 1
        return 1
    memo[n] = climb_stairs_memo(n - 1, memo) + climb_stairs_memo(n - 2, memo)
    return memo[n]


if __name__ == "__main__":
    assert find_peak_index([1, 2, 3, 1]) == 2
    assert climb_stairs_memo(0) == 1
    assert climb_stairs_memo(5) == 8
    print("示例断言通过。")
