"""Layer 2 check for l16_03_kahn_deadlock_check."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_valid_topological_order


def verify(mod, _target_path) -> None:
    fn = mod.kahn_toposort
    assert fn(0, []) == []
    assert_valid_topological_order(3, [], fn(3, []), "isolated")

    # DAG with duplicate edges and isolated vertex 5
    dag_edges = [(0, 1), (0, 1), (0, 2), (1, 3), (2, 3), (3, 4), (2, 4)]
    order = fn(6, dag_edges)
    if order is None:
        raise CheckFailure("无环 DAG（含重边）被误判为有环")
    assert_valid_topological_order(6, dag_edges, order, "dag-dup-edges")

    # Cycles / deadlocks
    for n, cyc in (
        (1, [(0, 0)]),
        (3, [(0, 1), (1, 2), (2, 1)]),
        (5, [(0, 1), (2, 3), (3, 4), (4, 2)]),
    ):
        if fn(n, cyc) is not None:
            raise CheckFailure(f"有环图 n={n}, edges={cyc} 应返回 None")
