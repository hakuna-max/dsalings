"""[填空] L16 · 补全 Kahn BFS 拓扑排序与环路死锁诊断

讲次：L16 · 教材：9.6.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/f21-kahn-bfs-topological-sort

要求：
- kahn_toposort(n, edges) -> list[int] | None：
  顶点数为 n（0..n-1），有向边 (u, v) 表示 u 必须在 v 之前执行（可能含重边或孤立点）。
  若为 DAG 返回任意合法拓扑序列；若存在环路死锁返回 None。
"""

from __future__ import annotations

from collections import deque


def kahn_toposort(n: int, edges: list[tuple[int, int]]) -> list[int] | None:
    # TODO: 统计入度表，BFS 剥离零入度顶点并检测环路死锁
    raise NotImplementedError("请补全 kahn_toposort")


if __name__ == "__main__":
    assert kahn_toposort(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) in (
        [0, 1, 2, 3],
        [0, 2, 1, 3],
    )
    assert kahn_toposort(3, [(0, 1), (1, 2), (2, 0)]) is None
    print("示例断言通过。")
