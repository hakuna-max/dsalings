"""[综合 Quiz] 模块 E · 稳定交易排序与乱序度审计

讲次：L13（模块 E 收官）· 教材：8.3–8.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/e09-quicksort-3way-dutch-flag

要求（均不得修改传入原列表，禁止调用 sorted() 或 .sort()）：
1. stable_sort_trades(trades)：在 Theta(n log n) 时间内对交易记录执行稳定升序排序。
2. count_out_of_order_pairs(timestamps)：在 Theta(n log n) 时间内统计时间戳序列中的逆序对总数。
"""


def stable_sort_trades(trades: list) -> list:
    # TODO: 返回稳定升序排序后的新列表（Theta(n log n)）
    raise NotImplementedError("请补全 stable_sort_trades")


def count_out_of_order_pairs(timestamps: list) -> int:
    # TODO: 返回逆序对总数（Theta(n log n)）
    raise NotImplementedError("请补全 count_out_of_order_pairs")


if __name__ == "__main__":
    assert stable_sort_trades([3, 1, 2, 1]) == [1, 1, 2, 3]
    assert count_out_of_order_pairs([5, 2, 6, 1]) == 4
    print("示例断言通过！")
