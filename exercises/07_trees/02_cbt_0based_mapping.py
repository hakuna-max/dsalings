"""[填空] L07 · 补全完全二叉树 0-based 顺序数组映射

讲次：L07 · 教材：5.2.4
讲义：https://learn.hakuna.work/courses/dsa/nodes/c05-cbt-array-mapping-0based

要求（全部采用 0-based 下标，节点总数为 n）：
- parent_index(i)：返回父节点下标；i == 0 返回 None；i < 0 抛 ValueError。
- left_child_index(i, n)：返回左孩子下标；越界（>= n）返回 None。
- right_child_index(i, n)：返回右孩子下标；越界（>= n）返回 None。
- last_non_leaf_index(n)：返回最后一个非叶节点下标；n <= 1 返回 -1。
- cbt_height(n)：返回含 n 个节点的完全二叉树高度（n == 0 返回 -1，n == 1 返回 0）。
"""


def parent_index(i: int) -> int | None:
    # TODO: 补全 0-based 父节点映射
    raise NotImplementedError("请补全 parent_index")


def left_child_index(i: int, n: int) -> int | None:
    # TODO: 补全 0-based 左孩子映射
    raise NotImplementedError("请补全 left_child_index")


def right_child_index(i: int, n: int) -> int | None:
    # TODO: 补全 0-based 右孩子映射
    raise NotImplementedError("请补全 right_child_index")


def last_non_leaf_index(n: int) -> int:
    # TODO: 补全最后一个非叶节点下标（n <= 1 返回 -1）
    raise NotImplementedError("请补全 last_non_leaf_index")


def cbt_height(n: int) -> int:
    # TODO: 补全完全二叉树高度 floor(log2 n)（空树返回 -1）
    raise NotImplementedError("请补全 cbt_height")


if __name__ == "__main__":
    assert parent_index(0) is None
    assert parent_index(3) == 1
    assert left_child_index(1, 5) == 3
    assert right_child_index(2, 5) is None
    assert last_non_leaf_index(5) == 1
    assert cbt_height(0) == -1 and cbt_height(8) == 3
    print("示例断言通过。")
