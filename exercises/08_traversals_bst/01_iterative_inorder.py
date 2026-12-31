"""[填空] L08 · 补全显式栈非递归中序遍历

讲次：L08 · 教材：5.3.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/c10-tree-dfs-traversals-iterative

要求：
- inorder_iterative(root)：使用显式栈返回二叉树的中序遍历序列（左 → 根 → 右）。
- 校验器会构造深度达 1500 的左偏斜树，因此严禁使用递归实现。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def inorder_iterative(root: TreeNode | None) -> list[int]:
    # TODO: 沿左链压栈 -> 弹出访问 -> 转向右子树
    raise NotImplementedError("请补全 inorder_iterative")


if __name__ == "__main__":
    root = TreeNode(4, TreeNode(2, TreeNode(1), TreeNode(3)), TreeNode(5))
    assert inorder_iterative(root) == [1, 2, 3, 4, 5]
    assert inorder_iterative(None) == []
    print("示例断言通过。")
