"""[填空] L11 · 补全流式 Top-K 容量 k 最小堆策略

讲次：L11 · 教材：7.5–7.6
讲义：https://learn.hakuna.work/courses/dsa/nodes/d17-heapq-topk-streaming

要求：
- stream_top_k(stream, k)：接受任意可迭代对象/生成器 stream，
  用 heapq 维护容量至多为 k 的最小堆，返回最大的 k 个元素（按降序排列）。
- 若 k <= 0 返回 []；若流中元素总数少于 k，返回全部元素（降序）。
- 禁止调用 sorted() 或 .sort()（流式场景下空间必须为 O(k)，时间 O(n log k)）。
"""

from __future__ import annotations

import heapq
from typing import Iterable


def stream_top_k(stream: Iterable, k: int) -> list:
    # TODO: 维护容量 k 的最小堆，最终逆序弹出返回降序 Top-K
    raise NotImplementedError("请补全 stream_top_k")


if __name__ == "__main__":
    gen = (x for x in [3, 1, 9, 5, 7, 2, 8])
    assert stream_top_k(gen, 3) == [9, 8, 7]
    assert stream_top_k([1, 2], 5) == [2, 1]
    assert stream_top_k([1, 2, 3], 0) == []
    print("示例断言通过！")
