"""[综合 Quiz] 模块 F · 骨干网造价规划与 ETL 调度

讲次：L16（模块 F 收官）· 教材：9.4–9.6
讲义：https://learn.hakuna.work/courses/dsa/nodes/f19-kruskal-mst-algorithm

要求：
1. min_backbone_cost(n, links) -> int | None：
   n 个节点（0..n-1），links 元素为 (u, v, cost)。
   返回连通全部节点的最小总铺设造价（n <= 1 返回 0；无法全部连通返回 None）。
2. schedule_etl_pipeline(tasks, deps) -> list[str] | None：
   tasks 为任务名列表，deps 元素为 (pre, post) 表示 pre 必须在 post 之前完成。
   使用带最小堆（heapq）的 Kahn 拓扑排序返回**字典序最小**的合法调度顺序；
   若存在循环依赖死锁，返回 None。
"""

from __future__ import annotations

import heapq


def min_backbone_cost(
    n: int,
    links: list[tuple[int, int, int]],
) -> int | None:
    # TODO: 使用 Kruskal + 并查集计算最小生成树总权值
    raise NotImplementedError("请补全 min_backbone_cost")


def schedule_etl_pipeline(
    tasks: list[str],
    deps: list[tuple[str, str]],
) -> list[str] | None:
    # TODO: 使用最小堆版 Kahn 拓扑排序输出字典序最小的调度序（有环返回 None）
    raise NotImplementedError("请补全 schedule_etl_pipeline")


if __name__ == "__main__":
    assert min_backbone_cost(4, [(0, 1, 1), (0, 2, 4), (1, 2, 2), (2, 3, 3)]) == 6
    assert schedule_etl_pipeline(["C", "A", "B"], [("C", "B")]) == ["A", "C", "B"]
    print("示例断言通过。")
