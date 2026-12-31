"""[综合 Quiz] 模块 D · 带优先级更新的告警调度器

讲次：L11（模块 D 收官）· 教材：6.4–7.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/d14-heap-priority-update-and-delete

要求：
结合哈希表（dict）与二叉堆（heapq 惰性删除）实现 AlertScheduler：
- upsert(alert_id: str, severity: int)：新增告警，或更新已有告警的严重度。
- remove(alert_id: str) -> bool：移除活跃告警（不存在返回 False）。
- pop_most_severe() -> tuple[str, int]：弹出并返回当前最严重告警 (alert_id, severity)；
  若严重度相同，弹出 alert_id 字典序较小者；无活跃告警抛出 IndexError。
- __len__() -> int：返回当前活跃告警数量（不含已过期堆项）。
- 禁止调用 sorted() 或 .sort()。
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
        # TODO: 更新权威字典 _active，并向最小堆压入 (-severity, alert_id)
        raise NotImplementedError("请补全 upsert")

    def remove(self, alert_id: str) -> bool:
        # TODO: 从 _active 中删除（惰性删除），存在返回 True 否则返回 False
        raise NotImplementedError("请补全 remove")

    def pop_most_severe(self) -> tuple[str, int]:
        # TODO: 持续弹出并跳过过期堆项，返回首个有效 (alert_id, severity)
        raise NotImplementedError("请补全 pop_most_severe")


if __name__ == "__main__":
    s = AlertScheduler()
    s.upsert("db-down", 5)
    s.upsert("cpu-high", 3)
    s.upsert("cpu-high", 8)  # 升级优先级
    assert s.pop_most_severe() == ("cpu-high", 8)
    assert s.remove("db-down") is True
    assert len(s) == 0
    print("示例断言通过。")
