"""Layer 2 check for l04_04_merge_sorted_lists."""

from __future__ import annotations

from checks._lib.invariants import assert_same_node_ids, build_list, to_python_list


def verify(mod, _target_path) -> None:
    fn = mod.merge_two_lists
    node_cls = mod.ListNode

    cases = [
        ([], []),
        ([], [1, 2, 3]),
        ([1, 2, 3], []),
        ([1], [0]),
        ([1, 3, 5, 7], [2, 4, 6]),
        ([-5, 0, 2, 2], [-3, 2, 9, 10]),
        (list(range(0, 100, 2)), list(range(1, 100, 2))),
    ]
    for a_vals, b_vals in cases:
        a_head, a_nodes = build_list(node_cls, a_vals)
        b_head, b_nodes = build_list(node_cls, b_vals)
        expected_ids = [id(n) for n in a_nodes] + [id(n) for n in b_nodes]
        merged = fn(a_head, b_head)
        assert_same_node_ids(expected_ids, merged, context=f"len={len(a_vals)}+{len(b_vals)}")
        assert to_python_list(merged) == sorted(a_vals + b_vals)
