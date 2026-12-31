"""Layer 2 check for l09_02_avl_double_rotation."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_avl_invariant


def verify(mod, _target_path) -> None:
    cls = mod.AVLNode
    reb = mod.rebalance

    # 1. LL with subtrees
    x = cls(10, left=cls(5, height=0), right=cls(15, height=0), height=1)
    y = cls(20, left=x, right=cls(25, height=0), height=2)
    z = cls(30, left=y, right=cls(35, height=0), height=3)
    r_ll = reb(z)
    h, cnt, ino = assert_avl_invariant(r_ll, "LL")
    if r_ll.val != 20 or h != 2 or cnt != 7 or ino != [5, 10, 15, 20, 25, 30, 35]:
        raise CheckFailure(f"LL 旋转结果异常：root={r_ll.val}, h={h}, cnt={cnt}, ino={ino}")

    # 2. LR with non-empty inner subtrees
    x2 = cls(20, left=cls(15, height=0), right=cls(25, height=0), height=1)
    y2 = cls(10, left=cls(5, height=0), right=x2, height=2)
    z2 = cls(30, left=y2, right=cls(35, height=0), height=3)
    r_lr = reb(z2)
    h2, cnt2, ino2 = assert_avl_invariant(r_lr, "LR")
    if r_lr.val != 20 or h2 != 2 or cnt2 != 7 or ino2 != [5, 10, 15, 20, 25, 30, 35]:
        raise CheckFailure(f"LR 双旋结果异常：root={r_lr.val}, h={h2}, cnt={cnt2}, ino={ino2}")

    # 3. RR with non-empty subtrees
    x3 = cls(30, left=cls(25, height=0), right=cls(35, height=0), height=1)
    y3 = cls(20, left=cls(15, height=0), right=x3, height=2)
    z3 = cls(10, left=cls(5, height=0), right=y3, height=3)
    r_rr = reb(z3)
    h3, cnt3, ino3 = assert_avl_invariant(r_rr, "RR")
    if r_rr.val != 20 or h3 != 2 or cnt3 != 7 or ino3 != [5, 10, 15, 20, 25, 30, 35]:
        raise CheckFailure(f"RR 旋转结果异常：root={r_rr.val}, h={h3}, cnt={cnt3}, ino={ino3}")

    # 4. RL with non-empty inner subtrees
    x4 = cls(20, left=cls(15, height=0), right=cls(25, height=0), height=1)
    y4 = cls(30, left=x4, right=cls(35, height=0), height=2)
    z4 = cls(10, left=cls(5, height=0), right=y4, height=3)
    r_rl = reb(z4)
    h4, cnt4, ino4 = assert_avl_invariant(r_rl, "RL")
    if r_rl.val != 20 or h4 != 2 or cnt4 != 7 or ino4 != [5, 10, 15, 20, 25, 30, 35]:
        raise CheckFailure(f"RL 双旋结果异常：root={r_rl.val}, h={h4}, cnt={cnt4}, ino={ino4}")

    # 5. Already balanced node stays rooted at itself
    bal = cls(10, left=cls(5, height=0), height=0)  # intentionally stale height 0
    r_bal = reb(bal)
    assert r_bal is bal and r_bal.height == 1
