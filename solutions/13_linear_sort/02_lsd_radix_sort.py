"""参考解：L13 · LSD（最低位优先）基数排序

循环不变式：完成第 d 轮（exp = 10^d）后，数组按最低 d+1 位数值非降序排列。
依赖每轮按位计数排序的稳定性（倒序写回）。
时间复杂度：Theta(d * (n + 10))；空间复杂度：Theta(n + 10)。
"""


def _counting_sort_by_digit(nums: list[int], exp: int) -> list[int]:
    count = [0] * 10
    for x in nums:
        count[(x // exp) % 10] += 1
    for d in range(1, 10):
        count[d] += count[d - 1]
    out = [0] * len(nums)
    for x in reversed(nums):
        digit = (x // exp) % 10
        count[digit] -= 1
        out[count[digit]] = x
    return out


def radix_sort_lsd(nums: list[int]) -> list[int]:
    if not nums:
        return []
    for x in nums:
        if x < 0:
            raise ValueError("LSD 基数排序仅支持非负整数")
    max_val = max(nums)
    out = list(nums)
    exp = 1
    while max_val // exp > 0:
        out = _counting_sort_by_digit(out, exp)
        exp *= 10
    return out


if __name__ == "__main__":
    assert radix_sort_lsd([]) == []
    assert radix_sort_lsd([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]
    print("示例断言通过。")
