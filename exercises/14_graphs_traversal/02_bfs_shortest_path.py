"""[填空] L14 · 补全 BFS 无权最短路径与前驱回溯

讲次：L14 · 教材：9.3.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/f05-bfs-unweighted-shortest-path-proof

要求：
- shortest_path_unweighted(adj, start, goal) -> list[str] | None：
  在无权图（可能有环）上返回从 start 到 goal 的一条最短路径顶点序列；
  若 start == goal 返回 [start]；若不可达返回 None。
"""

from __future__ import annotations

from collections import deque


def shortest_path_unweighted(
    adj: dict[str, list[str]],
    start: str,
    goal: str,
) -> list[str] | None:
    # TODO: 使用 BFS + parent 前驱字典定位并回溯最短路径
    raise NotImplementedError("请补全 shortest_path_unweighted")


if __name__ == "__main__":
    g = {
        "A": ["B", "C"],
        "B": ["D"],
        "C": ["D", "E"],
        "D": ["F"],
        "E": ["F"],
        "F": [],
    }
    p = shortest_path_unweighted(g, "A", "F")
    assert p is not None and len(p) == 4 and p[0] == "A" and p[-1] == "F"
    assert shortest_path_unweighted(g, "A", "A") == ["A"]
    assert shortest_path_unweighted(g, "F", "A") is None
    print("示例断言通过！")
