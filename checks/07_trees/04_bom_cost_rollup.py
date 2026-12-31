"""Layer 2 check for l07_04_bom_cost_rollup."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.BOMNode
    fn = mod.total_bom_cost

    if abs(fn(None) - 0.0) > 1e-9:
        raise CheckFailure("空 BOM 节点应返回 0.0")

    leaf = cls("芯片", 12.5)
    assert abs(fn(leaf) - 12.5) < 1e-9

    # 4-level BOM hierarchy
    resistor = cls("电阻", 0.1)
    cap = cls("电容", 0.25)
    pcb = cls("主板", 15.0, [(leaf, 2), (resistor, 10), (cap, 4)])  # 15 + 25 + 1 + 1 = 42.0
    battery = cls("电芯", 8.0)
    pack = cls("电池包", 5.0, [(battery, 6)])                       # 5 + 48 = 53.0
    device = cls("终端整机", 30.0, [(pcb, 1), (pack, 2)])           # 30 + 42 + 106 = 178.0

    got = fn(device)
    if abs(got - 178.0) > 1e-9:
        raise CheckFailure(
            f"4 级 BOM 汇总返回 {got}，期望 178.0",
            "请确认递归调用了 total_bom_cost(child)，而不是只乘 child.unit_cost。",
        )
