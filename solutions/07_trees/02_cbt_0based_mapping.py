"""参考解：L07 · 完全二叉树 0-based 顺序数组映射

所有函数时间复杂度与空间复杂度均为 O(1)。
"""


def parent_index(i: int) -> int | None:
    if i < 0:
        raise ValueError("下标 i 不能为负数")
    if i == 0:
        return None
    return (i - 1) // 2


def left_child_index(i: int, n: int) -> int | None:
    if i < 0 or n < 0:
        raise ValueError("i 与 n 必须非负")
    idx = 2 * i + 1
    return idx if idx < n else None


def right_child_index(i: int, n: int) -> int | None:
    if i < 0 or n < 0:
        raise ValueError("i 与 n 必须非负")
    idx = 2 * i + 2
    return idx if idx < n else None


def last_non_leaf_index(n: int) -> int:
    if n < 0:
        raise ValueError("n 必须非负")
    if n <= 1:
        return -1
    return n // 2 - 1


def cbt_height(n: int) -> int:
    if n < 0:
        raise ValueError("n 必须非负")
    if n == 0:
        return -1
    return n.bit_length() - 1


if __name__ == "__main__":
    assert parent_index(0) is None
    assert parent_index(3) == 1
    assert left_child_index(1, 5) == 3
    assert right_child_index(2, 5) is None
    assert last_non_leaf_index(5) == 1
    assert cbt_height(0) == -1 and cbt_height(8) == 3
    print("示例断言通过。")
