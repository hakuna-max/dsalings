"""Layer 2 check for l04_02_dummy_remove_all."""

from __future__ import annotations

from checks._lib.invariants import assert_same_node_ids, build_list, to_python_list


def verify(mod, _target_path) -> None:
    fn = mod.remove_all
    node_cls = mod.ListNode

    cases = [
        ([], 1),
        ([1], 1),
        ([1], 2),
        ([5, 5, 5, 5], 5),
        ([5, 5, 1, 2, 5, 5, 3, 5], 5),
        ([1, 2, 3, 4], 9),
    ]
    for vals, target in cases:
        head, nodes = build_list(node_cls, vals)
        kept_ids = [id(n) for n in nodes if n.val != target]
        kept_vals = [v for v in vals if v != target]
        new_head = fn(head, target)
        assert_same_node_ids(kept_ids, new_head, context=f"vals={vals}, target={target}")
        assert to_python_list(new_head) == kept_vals
