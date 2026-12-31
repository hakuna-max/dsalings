"""参考解：L11 · 对顶双堆实时流动态中位数

每次新元素先压入 _low -> 弹出 _low 最大值压入 _high -> 若 _high 更长再弹回 _low，
两步即可严格维护：-_low[0] <= _high[0] 与 0 <= len(_low) - len(_high) <= 1。
时间复杂度：add_num O(log n)，find_median O(1)；空间复杂度 O(n)。
"""

from __future__ import annotations

import heapq


class MedianFinder:
    def __init__(self) -> None:
        self._low: list[int] = []
        self._high: list[int] = []

    def add_num(self, num: int) -> None:
        heapq.heappush(self._low, -num)
        heapq.heappush(self._high, -heapq.heappop(self._low))
        if len(self._high) > len(self._low):
            heapq.heappush(self._low, -heapq.heappop(self._high))

    def find_median(self) -> float:
        if not self._low:
            raise ValueError("尚无数据，无法计算中位数")
        if len(self._low) > len(self._high):
            return float(-self._low[0])
        return (-self._low[0] + self._high[0]) / 2.0


if __name__ == "__main__":
    mf = MedianFinder()
    mf.add_num(1)
    mf.add_num(2)
    assert mf.find_median() == 1.5
    mf.add_num(3)
    assert mf.find_median() == 2.0
    print("示例断言通过。")
