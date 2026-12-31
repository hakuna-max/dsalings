"""参考解：L11 · heapq 模拟最大堆与自增序号消歧

压入三元组 (-priority, self._seq, payload)：
1) -priority 将最小堆转为最大优先级；
2) 严格递增 self._seq 保证比较永不触及不可比较的 dict payload，且天然满足 FIFO。
"""

from __future__ import annotations

import heapq


class MaxPriorityTaskQueue:
    def __init__(self) -> None:
        self._heap: list[tuple[int, int, dict]] = []
        self._seq = 0

    def __len__(self) -> int:
        return len(self._heap)

    def push(self, priority: int, payload: dict) -> None:
        self._seq += 1
        heapq.heappush(self._heap, (-priority, self._seq, payload))

    def pop(self) -> dict:
        if not self._heap:
            raise IndexError("pop from empty MaxPriorityTaskQueue")
        _, _, payload = heapq.heappop(self._heap)
        return payload


if __name__ == "__main__":
    pq = MaxPriorityTaskQueue()
    pq.push(5, {"id": "a"})
    pq.push(10, {"id": "urgent"})
    pq.push(5, {"id": "b"})
    assert pq.pop() == {"id": "urgent"}
    assert pq.pop() == {"id": "a"}
    assert pq.pop() == {"id": "b"}
    print("示例断言通过。")
