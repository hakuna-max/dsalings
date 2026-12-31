"""[填空] L07 · 补全左孩子右兄弟（LCRS）多叉树度量

讲次：L07 · 教材：5.2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/c07-general-tree-lcrs-representation

要求：
- LCRS 表示法用 first_child 指向长子（深度 +1），next_sibling 指向同辈右兄弟（深度不变）。
- lcrs_size(root)：返回以 root 为根的多叉树（不含 root 自身右侧兄弟）的节点总数。
- lcrs_height(root)：返回以 root 为根的多叉树高度（空树 -1，单节点 0）。
"""

from __future__ import annotations


class LCRSNode:
    def __init__(
        self,
        val: int,
        first_child: LCRSNode | None = None,
        next_sibling: LCRSNode | None = None,
    ) -> None:
        self.val = val
        self.first_child = first_child
        self.next_sibling = next_sibling


def lcrs_size(root: LCRSNode | None) -> int:
    # TODO: 统计以 root 为根的多叉树节点数（注意：不要把 root.next_sibling 算进 root 的子树！）
    raise NotImplementedError("请补全 lcrs_size")


def lcrs_height(root: LCRSNode | None) -> int:
    # TODO: 计算以 root 为根的多叉树高度（兄弟节点不增加深度）
    raise NotImplementedError("请补全 lcrs_height")


if __name__ == "__main__":
    # 根 1 有三个孩子 2, 3, 4；其中 3 有孩子 5
    n5 = LCRSNode(5)
    n4 = LCRSNode(4)
    n3 = LCRSNode(3, first_child=n5, next_sibling=n4)
    n2 = LCRSNode(2, next_sibling=n3)
    n1 = LCRSNode(1, first_child=n2)
    assert lcrs_size(n1) == 5
    assert lcrs_height(n1) == 2
    assert lcrs_height(None) == -1
    print("示例断言通过！")
