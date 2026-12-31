"""参考解：L07 · 供应链 BOM 树自底向上成本汇总

后序递归思想：先算所有子组件总成本，再乘用量并加上本层加工成本。
时间复杂度：O(|V| + |E|)（树上即 O(n)）；空间复杂度：O(h)。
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
    if root is None:
        return 0.0
    total = float(root.unit_cost)
    for child, qty in root.children:
        total += qty * total_bom_cost(child)
    return total


if __name__ == "__main__":
    screw = BOMNode("螺丝", 0.5)
    wheel = BOMNode("车轮总成", 20.0, [(screw, 4)])
    bike = BOMNode("自行车", 100.0, [(wheel, 2), (screw, 6)])
    assert abs(total_bom_cost(bike) - 147.0) < 1e-9
    print("示例断言通过！")
