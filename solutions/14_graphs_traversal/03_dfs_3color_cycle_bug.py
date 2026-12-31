"""参考解：L14 · 有向图三色 DFS 判环

颜色状态：0=白（未访问），1=灰（当前递归栈上），2=黑（已完全退出）。
仅当遇到指向灰色顶点（state[v] == 1）的后向边时，图中存在有向环。
时间复杂度：O(|V| + |E|)；空间复杂度：O(|V| + |E|)。
"""


def has_directed_cycle(n: int, edges: list[tuple[int, int]]) -> bool:
    adj: list[list[int]] = [[] for _ in range(n)]
    for u, v in edges:
        adj[u].append(v)

    color = [0] * n  # 0=WHITE, 1=GRAY, 2=BLACK

    def dfs(u: int) -> bool:
        color[u] = 1
        for v in adj[u]:
            if color[v] == 1:
                return True
            if color[v] == 0 and dfs(v):
                return True
        color[u] = 2
        return False

    for start in range(n):
        if color[start] == 0 and dfs(start):
            return True
    return False


if __name__ == "__main__":
    assert has_directed_cycle(4, [(0, 1), (0, 2), (1, 3), (2, 3)]) is False
    assert has_directed_cycle(3, [(0, 1), (1, 2), (2, 0)]) is True
    print("示例断言通过。")
