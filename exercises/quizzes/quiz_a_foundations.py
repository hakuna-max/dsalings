"""[综合 Quiz] 模块 A · 峰值二分与记忆化爬楼梯

讲次：L02（模块 A 收官）· 教材：1.3–2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/a04-binary-search-and-loop-invariant

要求：
1. find_peak_index(nums)：给定非空数组（相邻元素不相等，数组外视作 -∞），
   在 O(log n) 时间内返回任意一个局部峰值下标 i（比存在的相邻元素都大）。禁止导入 bisect。
2. climb_stairs_memo(n, memo=None)：每次可走 1 或 2 阶，返回登上 n 阶的方法总数
   （约定 n=0 -> 1, n=1 -> 1, n=2 -> 2）。保留函数名并使用记忆化，确保 n=25 调用次数 <= 51。
"""


def find_peak_index(nums: list[int]) -> int:
    # TODO: 使用 O(log n) 二分查找定位峰值
    raise NotImplementedError("请补全 find_peak_index")


def climb_stairs_memo(n: int, memo: dict[int, int] | None = None) -> int:
    # TODO: 补全记忆化递归（保持 O(n) 调用预算）
    raise NotImplementedError("请补全 climb_stairs_memo")


if __name__ == "__main__":
    p = find_peak_index([1, 2, 3, 1])
    assert p == 2
    assert climb_stairs_memo(0) == 1
    assert climb_stairs_memo(5) == 8
    print("示例断言通过。")
