"""[填空] L13 · 补全 LSD 基数排序按位稳定循环

讲次：L13 · 教材：8.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/e13-radix-sort-lsd-invariant

要求：
- radix_sort_lsd(nums)：对非负整数列表执行 LSD（最低位优先）基数排序，返回新升序列表。
- 若存在负数抛出 ValueError；不得修改原列表 nums。
- 禁止调用 sorted() 或 .sort()（每一数位请调用稳定的计数排序）。
"""


def _counting_sort_by_digit(nums: list[int], exp: int) -> list[int]:
    # TODO: 按 (x // exp) % 10 执行稳定计数排序（倒序写回）
    raise NotImplementedError("请补全 _counting_sort_by_digit")


def radix_sort_lsd(nums: list[int]) -> list[int]:
    # TODO: 校验非负、处理空表，按 exp = 1, 10, 100, ... 逐位调用稳定计数排序
    raise NotImplementedError("请补全 radix_sort_lsd")


if __name__ == "__main__":
    assert radix_sort_lsd([]) == []
    assert radix_sort_lsd([170, 45, 75, 90, 802, 24, 2, 66]) == [2, 24, 45, 66, 75, 90, 170, 802]
    print("示例断言通过！")
