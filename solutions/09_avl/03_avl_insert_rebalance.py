"""参考解：L09 · AVL 插入回溯与对数树高保持

插入路径自底向上更新高度并执行至多一次单/双旋即可恢复整棵树 AVL 平衡。
时间复杂度：插入与查找最坏均为 O(log n)；空间复杂度：O(n)。
"""

from __future__ import annotations


class AVLNode:
    def __init__(
        self,
        val: int,
        left: AVLNode | None = None,
        right: AVLNode | None = None,
        height: int = 0,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
        self.height = height


class AVLTree:
    def __init__(self) -> None:
        self.root: AVLNode | None = None

    @staticmethod
    def _h(node: AVLNode | None) -> int:
        return -1 if node is None else node.height

    def _update(self, node: AVLNode) -> None:
        node.height = 1 + max(self._h(node.left), self._h(node.right))

    def _bf(self, node: AVLNode) -> int:
        return self._h(node.left) - self._h(node.right)

    def _rotate_right(self, z: AVLNode) -> AVLNode:
        y = z.left
        assert y is not None
        z.left = y.right
        y.right = z
        self._update(z)
        self._update(y)
        return y

    def _rotate_left(self, z: AVLNode) -> AVLNode:
        y = z.right
        assert y is not None
        z.right = y.left
        y.left = z
        self._update(z)
        self._update(y)
        return y

    def _rebalance(self, node: AVLNode) -> AVLNode:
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

    def insert(self, key: int) -> None:
        def _ins(node: AVLNode | None) -> AVLNode:
            if node is None:
                return AVLNode(key)
            if key < node.val:
                node.left = _ins(node.left)
            elif key > node.val:
                node.right = _ins(node.right)
            else:
                return node
            return self._rebalance(node)

        self.root = _ins(self.root)

    def contains(self, key: int) -> bool:
        curr = self.root
        while curr is not None:
            if key == curr.val:
                return True
            curr = curr.left if key < curr.val else curr.right
        return False


if __name__ == "__main__":
    t = AVLTree()
    for x in (10, 20, 30, 40, 50, 25):
        t.insert(x)
    assert t.root is not None and t.root.height == 2
    assert t.contains(25) and not t.contains(99)
    print("示例断言通过！")
