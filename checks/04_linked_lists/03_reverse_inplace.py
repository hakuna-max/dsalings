"""Layer 2 check for l04_03_reverse_inplace."""

from __future__ import annotations

from checks._lib.invariants import assert_same_node_ids, build_list, to_python_list


def verify(mod, _target_path) -> None:
    fn = mod.reverse_list
    node_cls = mod.ListNode

    for vals in ([], [42], [1, 2], [1, 2, 3, 4, 5], list(range(200))):
        head, nodes = build_list(node_cls, vals)
        expected_ids = [id(n) for n in nodes]
        new_head = fn(head)
        assert_same_node_ids(expected_ids, new_head, context=f"len={len(vals)}")
        assert to_python_list(new_head) == list(reversed(vals))
