"""[填空] L07 · 补全多级供应链 BOM 树成本自底向上汇总

讲次：L07 · 教材：5.2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/c08-tree-recursion-height-and-bom

要求：
- BOMNode(name, unit_cost, children=None)：
  unit_cost 为当前物料/装配环节自身附加成本，
  children 为 list[tuple[BOMNode, int]]，每项为 (子组件, 所需数量 qty)。
- total_bom_cost(root)：自底向上递归计算整机总成本（root 为 None 返回 0.0）。
"""

from __future__ import annotations


class BOMNode:
    def __init__(
        self,
        name: str,
        unit_cost: float,
        children: list[tuple[BOMNode, int]] | None = None,
    ) -> None:
        self.name = name
        self.unit_cost = unit_cost
        self.children = children if children is not None else []


def total_bom_cost(root: BOMNode | None) -> float:
    # TODO: 递归累加自身 unit_cost 与各子组件的 qty * total_bom_cost(child)
    raise NotImplementedError("请补全 total_bom_cost")


if __name__ == "__main__":
    screw = BOMNode("螺丝", 0.5)
    wheel = BOMNode("车轮总成", 20.0, [(screw, 4)])
    bike = BOMNode("自行车", 100.0, [(wheel, 2), (screw, 6)])
    assert abs(total_bom_cost(bike) - 147.0) < 1e-9
    print("示例断言通过。")
