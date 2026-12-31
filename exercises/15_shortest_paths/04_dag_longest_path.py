"""[填空] L15 · 补全 DAG 拓扑序线性时间单源最长路

讲次：L15 · 教材：9.4.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/f14-dag-linear-shortest-path

要求：
- dag_longest_path(n, edges, src) -> list[float]：
  edges 元素为 (u, v, w)（允许负权与零权）。
  按拓扑序单趟松弛求解从 src 到各顶点的最长路径长度（不可达为 -math.inf，src 为 0.0）。
- 若图包含有向环（不是 DAG），抛出 ValueError。
- 时间复杂度 Theta(|V| + |E|)。
"""

from __future__ import annotations

import math
from collections import deque


def dag_longest_path(
    n: int,
    edges: list[tuple[int, int, int]],
    src: int,
) -> list[float]:
    # TODO: 用 Kahn 拓扑排序判环并获拓扑序，随后单趟松弛计算最长路
    raise NotImplementedError("请补全 dag_longest_path")


if __name__ == "__main__":
    edges = [(0, 1, 3), (0, 2, 2), (1, 3, 4), (2, 1, 5), (2, 3, 1)]
    assert dag_longest_path(4, edges, 0) == [0.0, 7.0, 2.0, 11.0]
    print("示例断言通过！")
