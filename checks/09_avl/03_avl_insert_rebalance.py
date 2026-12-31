"""Layer 2 check for l09_03_avl_insert_rebalance."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_avl_invariant


def verify(mod, _target_path) -> None:
    cls = mod.AVLTree

    # 1. Ascending 1..1000 (worst case for unbalanced BST!)
    t_asc = cls()
    for k in range(1, 1001):
        t_asc.insert(k)
    # Duplicate inserts must be ignored
    for k in (1, 500, 1000):
        t_asc.insert(k)
    h, cnt, ino = assert_avl_invariant(t_asc.root, "ascending-1000")
    upper = int(1.44 * math.log2(1002))
    if cnt != 1000 or ino != list(range(1, 1001)):
        raise CheckFailure(f"插入 1..1000 并重复插入后节点数 {cnt} 异常（期望 1000）")
    if h > upper:
        raise CheckFailure(f"AVL 树高 {h} 超过理论上界 {upper}")
    assert t_asc.contains(1) and t_asc.contains(777) and not t_asc.contains(1001)

    # 2. Descending 1000..1
    t_desc = cls()
    for k in range(1000, 0, -1):
        t_desc.insert(k)
    h2, cnt2, ino2 = assert_avl_invariant(t_desc.root, "descending-1000")
    assert cnt2 == 1000 and ino2 == list(range(1, 1001)) and h2 <= upper

    # 3. Zigzag sequence triggering LR & RL repeatedly
    t_zz = cls()
    seq = [50, 20, 80, 10, 30, 70, 90, 25, 27, 75, 72]
    for k in seq:
        t_zz.insert(k)
    h3, cnt3, ino3 = assert_avl_invariant(t_zz.root, "zigzag")
    assert cnt3 == len(seq) and ino3 == sorted(seq) and h3 <= 4
