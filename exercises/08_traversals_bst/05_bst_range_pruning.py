"""[填空] L08 · 补全 BST 区间查询 [low, high] 子树剪枝

讲次：L08 · 教材：5.4.2
讲义：https://learn.hakuna.work/courses/dsa/nodes/c15-bst-range-query-pruning

要求：
- range_query(root, low, high)：升序返回 BST 中所有满足 low <= node.val <= high 的键值。
- 必须利用 BST 有序性剪枝跳过越界子树（时间 O(h + k)）。
- 提示：每个节点请只读取一次 node.val 并存入局部变量 v，以便通过校验器的访问节点计数审计。
"""

from __future__ import annotations


class TreeNode:
    def __init__(self, val: int, left: TreeNode | None = None, right: TreeNode | None = None) -> None:
        self.val = val
        self.left = left
        self.right = right


def range_query(root: TreeNode | None, low: int, high: int) -> list[int]:
    # TODO: 剪枝中序遍历收集 [low, high] 区间内的所有键
    raise NotImplementedError("请补全 range_query")


if __name__ == "__main__":
    root = TreeNode(10, TreeNode(5, TreeNode(2), TreeNode(7)), TreeNode(15, TreeNode(12), TreeNode(20)))
    assert range_query(root, 6, 15) == [7, 10, 12, 15]
    assert range_query(root, 100, 200) == []
    print("示例断言通过！")
