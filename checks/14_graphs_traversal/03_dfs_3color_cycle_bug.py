"""Layer 2 check for l14_03_dfs_3color_cycle_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.has_directed_cycle
    cases = [
        (0, [], False),
        (1, [], False),
        (1, [(0, 0)], True),                                  # self-loop
        (4, [(0, 1), (0, 2), (1, 3), (2, 3)], False),         # diamond DAG
        (4, [(0, 1), (0, 1), (1, 2), (2, 3)], False),         # parallel edges in DAG
        (5, [(0, 1), (2, 3), (3, 4), (4, 2)], True),          # cycle in disconnected component
        (6, [(0, 1), (1, 2), (0, 2), (3, 4), (4, 5), (3, 5)], False),
        (4, [(0, 1), (1, 2), (2, 1), (2, 3)], True),          # 2-cycle
    ]
    for n, edges, exp in cases:
        got = fn(n, edges)
        if got is not exp:
            raise CheckFailure(
                f"n={n}, edges={edges} 返回 {got!r}，期望 {exp!r}",
                "请使用白(0)/灰(1)/黑(2)三色 DFS，仅在遇到灰色祖先（后向边）时判定有环。",
            )
