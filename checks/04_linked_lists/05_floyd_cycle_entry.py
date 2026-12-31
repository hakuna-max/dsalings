"""Layer 2 check for l04_05_floyd_cycle_entry."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import build_list


def verify(mod, _target_path) -> None:
    fn = mod.detect_cycle_entry
    node_cls = mod.ListNode

    # Acyclic lists
    for vals in ([], [1], [1, 2], [1, 2, 3, 4, 5]):
        head, _ = build_list(node_cls, vals)
        if fn(head) is not None:
            raise CheckFailure(f"无环链表 {vals} 应返回 None")

    # Single-node self loop
    head1, nodes1 = build_list(node_cls, [99], cycle_pos=0)
    if fn(head1) is not nodes1[0]:
        raise CheckFailure("单节点自环应返回该节点本身（使用 is 比较身份）")

    # Cycle entering at head, middle, and tail
    for length, pos in ((2, 0), (2, 1), (6, 0), (6, 2), (6, 5), (200, 73)):
        head, nodes = build_list(node_cls, list(range(length)), cycle_pos=pos)
        got = fn(head)
        if got is not nodes[pos]:
            raise CheckFailure(
                f"长度为 {length}、入环下标为 {pos} 的链表返回了错误节点",
                "请确保相遇后将另一指针重置回 head，并与 slow 同步每次前进 1 步。",
            )
