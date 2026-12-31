"""[改错] L11 · 修复 heapq 最大堆模拟与同优先级崩溃 Bug

讲次：L11 · 教材：7.6
讲义：https://learn.hakuna.work/courses/dsa/nodes/d16-python-heapq-and-custom-keys

要求：
- MaxPriorityTaskQueue：使用 Python 标准库 heapq 实现最大优先级任务队列：
  1. push(priority: int, payload: dict)：priority 越大越先弹出。
  2. pop() -> dict：返回最高优先级任务的 payload；同优先级按先入先出（FIFO）弹出；
     空队列抛出 IndexError。
"""

from __future__ import annotations

import heapq


class MaxPriorityTaskQueue:
    def __init__(self) -> None:
        self._heap: list = []

    def __len__(self) -> int:
        return len(self._heap)

    def push(self, priority: int, payload: dict) -> None:
        # TODO: 1) heapq 是最小堆，未对 priority 取负；2) 同优先级会比较 dict 并触发 TypeError！
        heapq.heappush(self._heap, (priority, payload))

    def pop(self) -> dict:
        if not self._heap:
            raise IndexError("pop from empty MaxPriorityTaskQueue")
        _, payload = heapq.heappop(self._heap)
        return payload


if __name__ == "__main__":
    pq = MaxPriorityTaskQueue()
    pq.push(5, {"id": "a"})
    pq.push(10, {"id": "urgent"})
    pq.push(5, {"id": "b"})
    assert pq.pop() == {"id": "urgent"}
    assert pq.pop() == {"id": "a"}
    assert pq.pop() == {"id": "b"}
    print("示例断言通过！")
