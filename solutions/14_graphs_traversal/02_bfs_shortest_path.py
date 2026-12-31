"""参考解：L14 · BFS 无权最短路径与前驱字典回溯

BFS 队列距离单调性引理保证首次发现 goal 时路径边数最少。
时间复杂度：O(|V| + |E|)；空间复杂度：O(|V|)。
"""

from __future__ import annotations

from collections import deque


def shortest_path_unweighted(
    adj: dict[str, list[str]],
    start: str,
    goal: str,
) -> list[str] | None:
    if start == goal:
        return [start]
    parent: dict[str, str | None] = {start: None}
    q: deque[str] = deque([start])
    while q:
        u = q.popleft()
        for v in adj.get(u, []):
            if v not in parent:
                parent[v] = u
                if v == goal:
                    path: list[str] = []
                    cur: str | None = goal
                    while cur is not None:
                        path.append(cur)
                        cur = parent[cur]
                    path.reverse()
                    return path
                q.append(v)
    return None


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
