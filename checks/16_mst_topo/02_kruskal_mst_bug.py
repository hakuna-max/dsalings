"""Layer 2 check for l16_02_kruskal_mst_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def _verify_spanning_tree(n: int, mst_edges: list[tuple[int, int, int]], orig_edges: list[tuple[int, int, int]]) -> int:
    if len(mst_edges) != max(0, n - 1):
        raise CheckFailure(f"生成树边数应为 {max(0, n - 1)}，实际为 {len(mst_edges)}")
    orig_set = {tuple(sorted((u, v))) + (w,) for u, v, w in orig_edges}
    p = list(range(n))

    def find(x: int) -> int:
        while p[x] != x:
            x = p[x]
        return x

    total = 0
    for u, v, w in mst_edges:
        if (tuple(sorted((u, v))) + (w,)) not in orig_set:
            raise CheckFailure(f"生成树包含不存在的边：{(u, v, w)}")
        ru, rv = find(u), find(v)
        if ru == rv:
            raise CheckFailure(f"生成树包含成环冗余边：{(u, v, w)}")
        p[ru] = rv
        total += w
    return total


def verify(mod, _target_path) -> None:
    fn = mod.kruskal_mst
    assert fn(0, []) == (0, [])
    assert fn(1, []) == (0, [])
    assert fn(3, [(0, 1, 1)]) is None  # disconnected

    # Disconnected with enough edges to form a triangle on {0,1,2} while node 3 is isolated!
    if fn(4, [(0, 1, 1), (1, 2, 2), (2, 0, 3)]) is not None:
        raise CheckFailure(
            "非连通图（含局部三角形但顶点 3 孤立）应返回 None",
            "请使用并查集跳过成环边，并在边数不足 n - 1 时返回 None。",
        )

    edges = [
        (0, 1, 4), (0, 2, 1), (1, 2, 2), (1, 3, 5),
        (2, 3, 8), (2, 4, 10), (3, 4, 2), (3, 5, 6), (4, 5, 3),
    ]
    res = fn(6, edges)
    if res is None:
        raise CheckFailure("连通图误返回了 None")
    total, mst = res
    actual = _verify_spanning_tree(6, mst, edges)
    if total != actual or total != 13:  # 1(0-2)+2(1-2)+5(1-3)+2(3-4)+3(4-5)=13
        raise CheckFailure(f"MST 总权值错误：返回 {total}（实际边和 {actual}），期望 13")
