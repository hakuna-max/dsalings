"""Layer 2 check for l08_06_bst_delete_two_children."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_bst_invariant


def _insert(cls, root, key: int):
    if root is None:
        return cls(key)
    if key < root.val:
        root.left = _insert(cls, root.left, key)
    elif key > root.val:
        root.right = _insert(cls, root.right, key)
    return root


def verify(mod, _target_path) -> None:
    cls = mod.TreeNode
    fn = mod.bst_delete

    assert fn(None, 1) is None

    # Build BST covering: leaf, 1-child, 2-children (succ=direct right), 2-children (deep succ)
    keys = [50, 30, 70, 20, 40, 60, 80, 65, 55, 75]
    root = None
    for k in keys:
        root = _insert(cls, root, k)
    remaining = set(keys)

    # Delete non-existent key
    root = fn(root, 999)
    assert assert_bst_invariant(root, "delete-miss") == sorted(remaining)

    # Delete root (deep successor 55), node with direct right successor (40? test 70 with 75), leaf, 1-child
    for target in (50, 30, 70, 20, 60, 75, 40, 80, 55, 65):
        root = fn(root, target)
        remaining.remove(target)
        got = assert_bst_invariant(root, f"delete-{target}")
        if got != sorted(remaining):
            raise CheckFailure(
                f"删除 {target} 后中序序列为 {got}，期望 {sorted(remaining)}",
                "双子节点删除时，复制 succ.val 后还必须执行 root.right = bst_delete(root.right, succ.val)。",
            )
    assert root is None
