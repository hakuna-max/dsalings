"""Layer 2 check for l14_04_bipartite_coloring."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.is_bipartite
    cases = [
        (0, [], True),
        (5, [], True),                                                     # isolated vertices
        (1, [(0, 0)], False),                                              # self-loop
        (6, [(i, (i + 1) % 6) for i in range(6)], True),                   # C_6 even cycle
        (5, [(i, (i + 1) % 5) for i in range(5)], False),                  # C_5 odd cycle
        # Disconnected: component {0,1} bipartite, component {2,3,4} triangle!
        (5, [(0, 1), (2, 3), (3, 4), (4, 2)], False),
        # Disconnected: two even cycles
        (8, [(0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4)], True),
    ]
    for n, edges, exp in cases:
        got = fn(n, edges)
        if got is not exp:
            raise CheckFailure(
                f"n={n}, edges={edges} 返回 {got!r}，期望 {exp!r}",
                "请确认遍历了所有未染色顶点以覆盖非连通分量，并处理自环。",
            )
