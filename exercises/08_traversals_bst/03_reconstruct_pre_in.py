"""[填空] L08 · 补全前序 + 中序 Theta(n) 唯一重建二叉树

讲次：L08 · 教材：5.3.1
讲义：https://learn.hakuna.work/courses/dsa/nodes/c12-unique-tree-reconstruction

要求：
- build_tree(preorder, inorder)：给定无重复键二叉树的前序与中序遍历序列，
  唯一重建并返回根节点（空序列返回 None）。
- 使用哈希表预存中序下标并传区间索引，确保时间复杂度为 Theta(n)（避免切片与线性查找）。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    # TODO: 构建 in_pos 哈希表，按索引区间递归还原左右子树
    raise NotImplementedError("请补全 build_tree")


if __name__ == "__main__":
    root = build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert root is not None and root.val == 3
    assert root.left is not None and root.left.val == 9
    assert root.right is not None and root.right.left is not None and root.right.left.val == 15
    print("示例断言通过。")
