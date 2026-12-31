"""参考解：模块 D 综合 Quiz（哈希表 + 惰性删除堆告警调度器）

dict 维护权威 severity 映射；heapq 存 (-severity, alert_id) 支持最大优先级与字典序消歧。
时间复杂度：upsert O(log n)，remove O(1)，pop_most_severe 摊还 O(log n)。
"""

from __future__ import annotations

import heapq


class AlertScheduler:
    def __init__(self) -> None:
        self._active: dict[str, int] = {}
        self._heap: list[tuple[int, str]] = []

    def __len__(self) -> int:
        return len(self._active)

    def upsert(self, alert_id: str, severity: int) -> None:
        self._active[alert_id] = severity
        heapq.heappush(self._heap, (-severity, alert_id))

    def remove(self, alert_id: str) -> bool:
        if alert_id not in self._active:
            return False
        del self._active[alert_id]
        return True

    def pop_most_severe(self) -> tuple[str, int]:
        while self._heap:
            neg_sev, aid = heapq.heappop(self._heap)
            sev = -neg_sev
            if aid in self._active and self._active[aid] == sev:
                del self._active[aid]
                return (aid, sev)
        raise IndexError("AlertScheduler 为空")


if __name__ == "__main__":
    s = AlertScheduler()
    s.upsert("db-down", 5)
    s.upsert("cpu-high", 3)
    s.upsert("cpu-high", 8)
    assert s.pop_most_severe() == ("cpu-high", 8)
    assert s.remove("db-down") is True
    assert len(s) == 0
    print("示例断言通过。")
