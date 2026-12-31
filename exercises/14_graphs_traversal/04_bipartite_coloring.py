"""[填空] L14 · 补全非连通无向图二分图双色判定

讲次：L14 · 教材：9.3.3 & 9.7.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/f08-undirected-cc-and-bipartite-check

要求：
- is_bipartite(n, edges)：给定顶点数 n（0..n-1）与无向边列表 edges，
  判断该图（可能不连通、可能含孤立点或自环）是否为二分图。
- 时间复杂度 O(|V| + |E|)。
"""

from __future__ import annotations

from collections import deque


def is_bipartite(n: int, edges: list[tuple[int, int]]) -> bool:
    # TODO: 构建无向邻接表，遍历所有未染色连通分量执行 BFS/DFS 双色交替染色
    raise NotImplementedError("请补全 is_bipartite")


if __name__ == "__main__":
    assert is_bipartite(4, [(0, 1), (1, 2), (2, 3), (3, 0)]) is True
    assert is_bipartite(3, [(0, 1), (1, 2), (2, 0)]) is False
    print("示例断言通过。")
