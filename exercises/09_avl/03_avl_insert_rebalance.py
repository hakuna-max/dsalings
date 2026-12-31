"""[填空] L09 · 补全 AVL 插入回溯更新与对数树高审计

讲次：L09 · 教材：5.5.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c23-avl-insert-rebalance-walk

要求：
- 补全 AVLTree：
  - insert(key)：按 BST 规则插入（重复键忽略），沿回溯路径更新 height 并调用单/双旋转恢复平衡。
  - contains(key)：返回 key 是否在树中。
- 课程统一口径：空树高度 -1，叶节点高度 0，BF = h(L) - h(R)。
- 连续插入有序序列 1..1000 后，树高须严格满足 height <= floor(1.44 * log2(n + 2))。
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
        # TODO: 更新高度并执行 LL/LR/RR/RL 平衡旋转
        raise NotImplementedError("请补全 _rebalance")

    def insert(self, key: int) -> None:
        # TODO: 递归插入并回溯调用 _rebalance，更新 self.root
        raise NotImplementedError("请补全 insert")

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
