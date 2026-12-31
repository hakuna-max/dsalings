"""Linked-list and structural invariant verification helpers."""

from __future__ import annotations

from typing import Any, Callable, Iterable

from .diagnostics import CheckFailure


def build_list(
    node_cls: Callable[..., Any],
    values: Iterable[Any],
    cycle_pos: int = -1,
) -> tuple[Any | None, list[Any]]:
    """Build a singly linked list from `values`.

    If `cycle_pos >= 0`, links the tail's `.next` to `nodes[cycle_pos]`.
    Returns `(head, nodes)`.
    """
    nodes = [node_cls(v) for v in values]
    if not nodes:
        if cycle_pos >= 0:
            raise ValueError("空链表无法创建环")
        return None, []
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if cycle_pos >= 0:
        nodes[-1].next = nodes[cycle_pos]
    return nodes[0], nodes


def to_python_list(head: Any | None, max_len: int = 10000) -> list[Any]:
    """Convert linked list to Python list while guarding against unexpected cycles."""
    values: list[Any] = []
    seen: set[int] = set()
    curr = head
    while curr is not None:
        nid = id(curr)
        if nid in seen:
            raise CheckFailure(
                message="检测到链表中存在意外环路（自环或尾指针未断链）",
                detail="请检查指针更新顺序，确保尾节点或新节点没有回指到已访问节点。",
            )
        if len(values) >= max_len:
            raise CheckFailure(
                message=f"链表遍历长度超过安全上限 {max_len}",
                detail="可能存在死循环或错误指针回指。",
            )
        seen.add(nid)
        values.append(curr.val)
        curr = curr.next
    return values


def collect_node_ids(head: Any | None, max_len: int = 10000) -> list[int]:
    """Return ordered list of `id(node)` while guarding against cycles."""
    ids: list[int] = []
    seen: set[int] = set()
    curr = head
    while curr is not None:
        nid = id(curr)
        if nid in seen:
            raise CheckFailure(
                message="检测到链表中存在意外环路",
                detail="请检查节点指针连接顺序，防止出现循环引用。",
            )
        if len(ids) >= max_len:
            raise CheckFailure(
                message=f"链表遍历长度超过安全上限 {max_len}",
                detail="可能存在死循环或错误指针回指。",
            )
        seen.add(nid)
        ids.append(nid)
        curr = curr.next
    return ids


def assert_same_node_ids(
    expected_ids: Iterable[int],
    head: Any | None,
    max_len: int = 10000,
    context: str = "",
) -> None:
    """Assert the output list reuses the exact same node objects (no new allocation)."""
    expected_set = set(expected_ids)
    actual_ids = collect_node_ids(head, max_len=max_len)
    actual_set = set(actual_ids)
    if actual_set != expected_set or len(actual_ids) != len(expected_set):
        missing = len(expected_set - actual_set)
        extra = len(actual_set - expected_set)
        prefix = f"[{context}] " if context else ""
        raise CheckFailure(
            message=f"{prefix}原地节点复用校验失败（丢失原节点 {missing} 个，新建/多余节点 {extra} 个）",
            detail="本题要求在原链表节点上直接修改 next 指针，不得创建新的 ListNode 对象或丢失节点。",
        )
