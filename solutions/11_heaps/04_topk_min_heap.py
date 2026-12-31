"""参考解：L11 · 流式 Top-K（容量 k 最小堆）

堆顶维护当前 Top-K 集合中的最小值作为淘汰门槛。
时间复杂度：O(n log k)；空间复杂度：O(k)。
"""

from __future__ import annotations

import heapq
from typing import Iterable


def stream_top_k(stream: Iterable, k: int) -> list:
    if k <= 0:
        return []
    heap: list = []
    for item in stream:
        if len(heap) < k:
            heapq.heappush(heap, item)
        elif item > heap[0]:
            heapq.heapreplace(heap, item)
    out: list = []
    while heap:
        out.append(heapq.heappop(heap))
    out.reverse()
    return out


if __name__ == "__main__":
    gen = (x for x in [3, 1, 9, 5, 7, 2, 8])
    assert stream_top_k(gen, 3) == [9, 8, 7]
    assert stream_top_k([1, 2], 5) == [2, 1]
    assert stream_top_k([1, 2, 3], 0) == []
    print("示例断言通过。")
