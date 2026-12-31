"""参考解：模块 C 综合 Quiz（AVL 自平衡价格区间索引）

- add_price：AVL 递归插入 + 四型旋转自平衡，最坏 O(log n)。
- query_range：BST 有序剪枝收集，最坏 O(log n + k)。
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

    @staticmethod
    def _h(node: _Node | None) -> int:
        return -1 if node is None else node.height

    def _update(self, node: _Node) -> None:
        node.height = 1 + max(self._h(node.left), self._h(node.right))

    def _bf(self, node: _Node) -> int:
        return self._h(node.left) - self._h(node.right)

    def _rotate_right(self, z: _Node) -> _Node:
        y = z.left
        assert y is not None
        z.left = y.right
        y.right = z
        self._update(z)
        self._update(y)
        return y

    def _rotate_left(self, z: _Node) -> _Node:
        y = z.right
        assert y is not None
        z.right = y.left
        y.left = z
        self._update(z)
        self._update(y)
        return y

    def _rebalance(self, node: _Node) -> _Node:
        self._update(node)
        bf = self._bf(node)
        if bf > 1:
            assert node.left is not None
            if self._bf(node.left) < 0:
                node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        if bf < -1:
            assert node.right is not None
            if self._bf(node.right) > 0:
                node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        return node

    def add_price(self, price: int) -> None:
        def _ins(node: _Node | None) -> _Node:
            if node is None:
                return _Node(price)
            if price < node.val:
                node.left = _ins(node.left)
            elif price > node.val:
                node.right = _ins(node.right)
            else:
                return node
            return self._rebalance(node)

        self.root = _ins(self.root)

    def query_range(self, low: int, high: int) -> list[int]:
        out: list[int] = []
        if low > high:
            return out

        def _dfs(node: _Node | None) -> None:
            if node is None:
                return
            v = node.val
            if v > low:
                _dfs(node.left)
            if low <= v <= high:
                out.append(v)
            if v < high:
                _dfs(node.right)

        _dfs(self.root)
        return out


if __name__ == "__main__":
    idx = PriceIndex()
    for p in (10, 20, 30, 40, 50, 60, 70):
        idx.add_price(p)
    assert idx.root is not None and idx.root.height == 2
    assert idx.query_range(25, 60) == [30, 40, 50, 60]
    print("示例断言通过。")
