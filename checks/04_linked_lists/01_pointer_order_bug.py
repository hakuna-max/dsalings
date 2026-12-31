"""Layer 2 check for l04_01_pointer_order_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_same_node_ids, build_list, to_python_list


def verify(mod, _target_path) -> None:
    fn = mod.insert_after
    node_cls = mod.ListNode

    # Middle insert + exact node id conservation
    head, nodes = build_list(node_cls, [10, 30, 40])
    new_node = node_cls(20)
    expected_ids = [id(n) for n in nodes] + [id(new_node)]
    fn(nodes[0], new_node)
    assert_same_node_ids(expected_ids, head, context="中部插入")
    assert to_python_list(head) == [10, 20, 30, 40]

    # Tail insert
    tail_new = node_cls(50)
    expected_ids.append(id(tail_new))
    fn(nodes[-1], tail_new)
    assert_same_node_ids(expected_ids, head, context="尾部插入")
    assert to_python_list(head) == [10, 20, 30, 40, 50]

    # None guard
    for a, b in ((None, node_cls(1)), (node_cls(1), None)):
        try:
            fn(a, b)
            raise CheckFailure("传入 None 时 insert_after 应抛出 ValueError")
        except ValueError:
            pass
