"""Layer 2 check for quiz_f_graphs."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    mst = mod.min_backbone_cost
    sched = mod.schedule_etl_pipeline

    assert mst(0, []) == 0
    assert mst(1, []) == 0
    assert mst(4, [(0, 1, 1), (1, 2, 1), (2, 0, 1)]) is None
    links = [(0, 1, 3), (0, 2, 1), (1, 2, 2), (1, 3, 4), (2, 3, 5), (3, 4, 2)]
    got_cost = mst(5, links)
    if got_cost != 9:  # 1(0-2) + 2(1-2) + 4(1-3) + 2(3-4) = 9
        raise CheckFailure(f"min_backbone_cost 返回 {got_cost}，期望 9")

    # Deterministic lexicographical topological schedule
    tasks = ["load_dw", "extract_crm", "extract_erp", "clean", "report"]
    deps = [
        ("extract_erp", "clean"),
        ("extract_crm", "clean"),
        ("clean", "load_dw"),
        ("load_dw", "report"),
    ]
    exp_sched = ["extract_crm", "extract_erp", "clean", "load_dw", "report"]
    got_sched = sched(tasks, deps)
    if got_sched != exp_sched:
        raise CheckFailure(
            f"ETL 调度结果 {got_sched}，期望字典序最小序列 {exp_sched}",
            "请将 Kahn 算法中的普通队列替换为 heapq 最小堆。",
        )

    assert sched(["a", "b", "c"], [("a", "b"), ("b", "c"), ("c", "a")]) is None
    assert sched([], []) == []
