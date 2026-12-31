"""Layer 2 check for quiz_c_trees."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import CountingTreeNode, assert_avl_invariant


def _clone_counting(node, counter: dict[str, int]) -> CountingTreeNode | None:
    if node is None:
        return None
    return CountingTreeNode(
        node.val,
        left=_clone_counting(node.left, counter),
        right=_clone_counting(node.right, counter),
        height=node.height,
        counter=counter,
    )


def verify(mod, _target_path) -> None:
    idx = mod.PriceIndex()
    assert idx.query_range(0, 100) == []

    # Sorted insertion 1..511 -> worst case for plain BST, height 8 for perfect AVL
    for p in range(1, 512):
        idx.add_price(p)
    idx.add_price(100)  # duplicate ignored

    h, cnt, ino = assert_avl_invariant(idx.root, "PriceIndex-511")
    if cnt != 511 or ino != list(range(1, 512)):
        raise CheckFailure(f"插入 1..511 后树内容异常：cnt={cnt}")
    if h > 12:
        raise CheckFailure(f"AVL 树高 {h} 过高（期望 <= 12）")

    # Verify range query results
    got = idx.query_range(250, 255)
    if got != [250, 251, 252, 253, 254, 255]:
        raise CheckFailure(f"query_range(250, 255) 返回 {got}")
    assert idx.query_range(600, 700) == []
    assert idx.query_range(300, 200) == []

    # Deterministic pruning audit using CountingTreeNode shadow copy
    counter = {"visits": 0}
    orig_root = idx.root
    idx.root = _clone_counting(orig_root, counter)
    try:
        counter["visits"] = 0
        got_pruned = idx.query_range(250, 255)
        if got_pruned != [250, 251, 252, 253, 254, 255]:
            raise CheckFailure(f"剪枝审计区间查询返回值错误：{got_pruned}")
        if counter["visits"] > 50:
            raise CheckFailure(
                f"511 节点 AVL 树查询 [250, 255] 访问了 {counter['visits']} 次（上限 50）",
                "请在 query_range 中按 v > low / v < high 剪枝，并将 node.val 存入局部变量。",
            )
    finally:
        idx.root = orig_root
