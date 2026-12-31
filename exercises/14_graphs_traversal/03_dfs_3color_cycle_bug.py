"""[改错] L14 · 修复有向图二色判环误报菱形 DAG 为有环

讲次：L14 · 教材：9.3.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/f07-dfs-edge-classification-and-cycle

要求：
- has_directed_cycle(n, edges)：给定顶点数 n（0..n-1）与有向边列表 edges，
  使用白(0)/灰(1)/黑(2)三色 DFS 准确判断图中是否存在有向环（含自环与非连通分量）。
"""


def has_directed_cycle(n: int, edges: list[tuple[int, int]]) -> bool:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)

    # TODO: 二色 visited 把“已完成节点”也判作环路，会误判菱形 DAG！请改为三色法。
    visited: set[int] = set()

    def dfs(u: int) -> bool:
        visited.add(u)
        for v in adj[u]:
            if v in visited:
                return True
            if dfs(v):
                return True
        return False

    for start in range(n):
        if start not in visited:
            if dfs(start):
                return True
    return False


if __name__ == "__main__":
    # 菱形 DAG（无环！）：0 -> 1, 0 -> 2, 1 -> 3, 2 -> 3
    assert has_directed_cycle(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) is False
    assert has_directed_cycle(3, [(0, 1), (1, 2), (2, 0)]) is True
    print("示例断言通过！")
