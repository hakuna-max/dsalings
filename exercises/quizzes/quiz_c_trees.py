"""[综合 Quiz] 模块 C · AVL 自平衡价格区间索引

讲次：L09（模块 C 收官）· 教材：5.4–5.5
讲义：https://learn.hakuna.work/courses/dsa/nodes/c23-avl-insert-rebalance-walk

要求：
实现基于 AVL 树的 PriceIndex：
- add_price(price: int)：插入商品价格（重复价格忽略），维持严格 AVL 平衡
  （空树高度 -1，叶高度 0，BF = hL - hR ∈ {-1, 0, +1}）。
- query_range(low: int, high: int) -> list[int]：升序返回 [low, high] 区间内的所有价格，
  必须利用 BST 有序性剪枝跳过越界子树（每个节点仅读取一次 node.val 存入局部变量）。
- 请保留 self.root 属性便于校验器执行 AVL 不变量与剪枝计数审计。
"""

from __future__ import annotations


class _Node:
    def __init__(self, val: int) -> None:
        self.val = val
        self.left: _Node | None = None
        self.right: _Node | None = None
        self.height = 0


class PriceIndex:
    def __init__(self) -> None:
        self.root: _Node | None = None

    def add_price(self, price: int) -> None:
        # TODO: AVL 插入并保持自平衡
        raise NotImplementedError("请补全 add_price")

    def query_range(self, low: int, high: int) -> list[int]:
        # TODO: 剪枝区间查询，升序返回 [low, high] 内的所有价格
        raise NotImplementedError("请补全 query_range")


if __name__ == "__main__":
    idx = PriceIndex()
    for p in (10, 20, 30, 40, 50, 60, 70):
        idx.add_price(p)
    assert idx.root is not None and idx.root.height == 2
    assert idx.query_range(25, 60) == [30, 40, 50, 60]
    print("示例断言通过！")
