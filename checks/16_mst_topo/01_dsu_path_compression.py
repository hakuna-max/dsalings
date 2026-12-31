"""Layer 2 check for l16_01_dsu_path_compression."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    dsu = mod.DisjointSet(6)
    # Manually construct a deep chain 5 -> 4 -> 3 -> 2 -> 1 -> 0 to test path compression directly
    dsu._parent = [0, 0, 1, 2, 3, 4]
    root = dsu.find(5)
    if root != 0:
        raise CheckFailure(f"find(5) 返回 {root}，期望 0")
    for node in (1, 2, 3, 4, 5):
        if dsu._parent[node] != 0:
            raise CheckFailure(
                f"路径压缩未生效：节点 {node} 的 _parent 仍为 {dsu._parent[node]}（期望直指根 0）",
                "请在 find 中将沿途每个节点的 _parent 改写为 root。",
            )

    # Large union-by-rank stress test (n = 2000)
    n = 2000
    dsu2 = mod.DisjointSet(n)
    for i in range(n - 1):
        assert dsu2.union(i, i + 1) is True
    assert dsu2.components == 1
    assert dsu2.union(0, n - 1) is False
    assert dsu2.connected(0, n - 1) is True
    max_rank = max(dsu2._rank)
    if max_rank > 12:
        raise CheckFailure(
            f"按秩合并失效：n={n} 时最大 rank={max_rank}（期望 <= 12）",
            "仅当两棵树根秩相等时合并后的根秩才 +1。",
        )
