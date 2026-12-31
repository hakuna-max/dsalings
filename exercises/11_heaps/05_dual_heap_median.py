"""[填空] L11 · 补全对顶双堆维护实时流动态中位数

讲次：L11 · 教材：7.5–7.6
讲义：https://learn.hakuna.work/courses/dsa/nodes/d19-dual-heap-streaming-median

要求：
实现 MedianFinder：
- _low 维护较小半区（用取负模拟最大堆）；_high 维护较大半区（最小堆）。
- 始终维持 len(_low) == len(_high) 或 len(_low) == len(_high) + 1，
  以及 -_low[0] <= _high[0]。
- add_num(num)：O(log n) 插入；find_median() -> float：O(1) 返回中位数（空时抛 ValueError）。
- 禁止调用 sorted() 或 .sort()；请保留 _low / _high 属性供校验器审计。
"""

from __future__ import annotations

import heapq


class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []   # 取负模拟最大堆（存较小半区）
        self._high: list[int] = []  # 最小堆（存较大半区）

    def add_num(self, num: int) -> None:
        # TODO: 插入并维持规模差 <= 1 与双堆顶有序边界
        raise NotImplementedError("请补全 add_num")

    def find_median(self) -> float:
        # TODO: 空时抛 ValueError；奇数取 _low 堆顶，偶数取两堆顶均值
        raise NotImplementedError("请补全 find_median")


if __name__ == "__main__":
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    print("示例断言通过。")
