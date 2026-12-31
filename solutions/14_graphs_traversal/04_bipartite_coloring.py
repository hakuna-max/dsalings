"""参考解：L14 · 无向图二分图双色判定（兼容非连通图）

外层遍历全部 0..n-1 确保覆盖每个连通分量；BFS 交替染 0 / 1 两色检测奇环。
时间复杂度：O(|V| + |E|)；空间复杂度：O(|V| + |E|)。
"""

from __future__ import annotations

from collections import deque


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        if u == v:
            return False
        adj[u].append(v)
        adj[v].append(u)

    color = [-1] * n
    for start in range(n):
        if color[start] != -1:
            continue
        color[start] = 0
        q: deque[int] = deque([start])
        while q:
            u = q.popleft()
            next_color = 1 - color[u]
            for v in adj[u]:
                if color[v] == -1:
                    color[v] = next_color
                    q.append(v)
                elif color[v] != next_color:
                    return False
    return True


if __name__ == "__main__":
    assert is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) is True
    assert is_bipartite(3, [(0, 1), (1, 2), (2, 0)]) is False
    print("示例断言通过！")
