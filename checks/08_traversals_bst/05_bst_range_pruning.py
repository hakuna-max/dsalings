"""Layer 2 check for l08_05_bst_range_pruning."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import CountingTreeNode


def _build_balanced(lo: int, hi: int, counter: dict[str, int]) -> CountingTreeNode | None:
    if lo > hi:
        return None
    mid = (lo + hi) // 2
    return CountingTreeNode(
        mid,
        left=_build_balanced(lo, mid - 1, counter),
        right=_build_balanced(mid + 1, hi, counter),
        counter=counter,
    )


def verify(mod, _target_path) -> None:
    fn = mod.range_query
    assert fn(None, 0, 10) == []

    counter = {"visits": 0}
    root = _build_balanced(1, 1023, counter)

    # Normal small query
    counter["visits"] = 0
    got = fn(root, 500, 505)
    exp = [500, 501, 502, 503, 504, 505]
    if got != exp:
        raise CheckFailure(f"range_query(root, 500, 505) 返回 {got}，期望 {exp}")
    if counter["visits"] > 60:
        raise CheckFailure(
            f"1023 节点平衡 BST 上查询 [500, 505] 访问了 {counter['visits']} 次（上限 60）",
            "请确保在 v <= low 时跳过左子树、v >= high 时跳过右子树，并将 node.val 存入局部变量。",
        )

    # Empty range & single point & boundary checks
    counter["visits"] = 0
    assert fn(root, 2000, 3000) == []
    assert counter["visits"] <= 20

    assert fn(root, 1, 1) == [1]
    assert fn(root, 1023, 1023) == [1023]
    assert fn(root, 100, 50) == []
