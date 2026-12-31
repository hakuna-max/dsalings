"""Layer 2 check for l08_03_reconstruct_pre_in."""

from __future__ import annotations

import time

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import tree_inorder, tree_preorder


def _build_perfect(lo: int, hi: int, pre_out: list[int], in_out: list[int]) -> None:
    if lo > hi:
        return
    mid = (lo + hi) // 2
    pre_out.append(mid)
    _build_perfect(lo, mid - 1, pre_out, in_out)
    in_out.append(mid)
    _build_perfect(mid + 1, hi, pre_out, in_out)


def verify(mod, _target_path) -> None:
    fn = mod.build_tree
    assert fn([], []) is None
    single = fn([1], [1])
    assert tree_preorder(single) == [1] and tree_inorder(single) == [1]

    cases = [
        ([3, 9, 20, 15, 7], [9, 3, 15, 20, 7]),
        ([1, 2, 3, 4], [4, 3, 2, 1]),   # left-skewed
        ([1, 2, 3, 4], [1, 2, 3, 4]),   # right-skewed
        ([10, 5, 2, 7, 15, 12, 20], [2, 5, 7, 10, 12, 15, 20]),
    ]
    for pre, ino in cases:
        root = fn(pre, ino)
        got_pre = tree_preorder(root)
        got_ino = tree_inorder(root)
        if got_pre != pre or got_ino != ino:
            raise CheckFailure(
                f"重建树遍历不匹配：got_pre={got_pre}, got_ino={got_ino}",
                f"期望：pre={pre}, ino={ino}",
            )

    # Balanced tree of 2047 nodes (height 10) timing check
    pre_big: list[int] = []
    in_big: list[int] = []
    _build_perfect(1, 2047, pre_big, in_big)
    t0 = time.monotonic()
    root_big = fn(pre_big, in_big)
    elapsed = time.monotonic() - t0
    if tree_preorder(root_big) != pre_big or tree_inorder(root_big) != in_big:
        raise CheckFailure("大规模平衡树重建结果不匹配")
    if elapsed > 0.2:
        raise CheckFailure(f"2047 节点重建耗时 {elapsed:.3f}s，请使用哈希表索引避免 O(n^2)")
