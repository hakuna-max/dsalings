"""参考解：L08 · 前序 + 中序 Theta(n) 唯一重建二叉树

用哈希表 O(1) 定位根节点在中序中的下标，并传递闭区间 [l, r] 消除切片拷贝。
时间复杂度：Theta(n)；空间复杂度：O(n)。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def build_tree(preorder: list[int], inorder: list[int]) -> TreeNode | None:
    if len(preorder) != len(inorder):
        raise ValueError("前序与中序序列长度必须一致")
    if not preorder:
        return None
    in_pos = {val: idx for idx, val in enumerate(inorder)}

    def _build(pre_l: int, pre_r: int, in_l: int, in_r: int) -> TreeNode | None:
        if pre_l > pre_r:
            return None
        root_val = preorder[pre_l]
        mid = in_pos[root_val]
        left_size = mid - in_l
        node = TreeNode(root_val)
        node.left = _build(pre_l + 1, pre_l + left_size, in_l, mid - 1)
        node.right = _build(pre_l + left_size + 1, pre_r, mid + 1, in_r)
        return node

    return _build(0, len(preorder) - 1, 0, len(inorder) - 1)


if __name__ == "__main__":
    root = build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert root is not None and root.val == 3
    assert root.left is not None and root.left.val == 9
    assert root.right is not None and root.right.left is not None and root.right.left.val == 15
    print("示例断言通过。")
