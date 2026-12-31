"""Layer 2 check for l14_02_bfs_shortest_path."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def _assert_valid_path(adj: dict[str, list[str]], path: list[str], start: str, goal: str, exp_edges: int) -> None:
    if not path or path[0] != start or path[-1] != goal:
        raise CheckFailure(f"路径端点错误：{path}，期望从 {start} 到 {goal}")
    if len(path) - 1 != exp_edges:
        raise CheckFailure(f"路径 {path} 边数为 {len(path) - 1}，非最短边数 {exp_edges}")
    for u, v in zip(path, path[1:]):
        if v not in adj.get(u, []):
            raise CheckFailure(f"路径包含不存在的边：{u} -> {v}")


def verify(mod, _target_path) -> None:
    fn = mod.shortest_path_unweighted
    assert fn({}, "S", "S") == ["S"]
    assert fn({}, "S", "T") is None

    # Cyclic graph with a long detour (len 5) and a short route (len 2)
    g = {
        "S": ["A", "X"],
        "A": ["B", "S"],
        "B": ["C"],
        "C": ["D"],
        "D": ["T"],
        "X": ["T"],
        "T": ["S"],
        "ISOLATED": ["ISOLATED"],
    }
    p = fn(g, "S", "T")
    if p is None:
        raise CheckFailure("可达节点返回了 None")
    _assert_valid_path(g, p, "S", "T", exp_edges=2)
    assert fn(g, "S", "ISOLATED") is None
    assert fn(g, "X", "A") is not None
    _assert_valid_path(g, fn(g, "X", "A"), "X", "A", exp_edges=3)
