"""Layer 2 check for quiz_b_linear."""

from __future__ import annotations

from collections import OrderedDict

from checks._lib.diagnostics import CheckFailure


def _audit_links(cache, context: str) -> None:
    head = cache._head
    tail = cache._tail
    seen = 0
    curr = head
    limit = cache.capacity + 5
    while curr is not tail:
        nxt = curr.next
        if nxt is None or nxt.prev is not curr:
            raise CheckFailure(
                f"[{context}] 双向链表 prev/next 指针不一致",
                "请检查 _remove / _push_front 是否完整更新了前后双向指针。",
            )
        curr = nxt
        seen += 1
        if seen > limit:
            raise CheckFailure(f"[{context}] 双向链表疑似成环或未正确淘汰旧节点")
    data_nodes = seen - 1
    if data_nodes != len(cache._map):
        raise CheckFailure(
            f"[{context}] 链表节点数（{data_nodes}）与 _map 键数（{len(cache._map)}）不一致",
            "淘汰最旧节点时必须同时更新链表和 _map。",
        )


def verify(mod, _target_path) -> None:
    cls = mod.LRUCache

    # Capacity = 1 edge case
    c1 = cls(1)
    assert c1.get(1) == -1
    c1.put(1, 10)
    c1.put(1, 11)
    assert c1.get(1) == 11
    c1.put(2, 20)
    assert c1.get(1) == -1 and c1.get(2) == 20
    _audit_links(c1, "cap=1")

    # Classic update & eviction sequence
    c2 = cls(2)
    c2.put(1, 1)
    c2.put(2, 2)
    assert c2.get(1) == 1
    c2.put(3, 3)  # evicts 2
    assert c2.get(2) == -1
    c2.put(4, 4)  # evicts 1
    assert c2.get(1) == -1
    assert c2.get(3) == 3
    assert c2.get(4) == 4
    c2.put(3, 33)  # update in-place keeps 4 alive
    c2.put(5, 5)   # evicts 4
    assert c2.get(4) == -1
    assert c2.get(3) == 33 and c2.get(5) == 5
    _audit_links(c2, "update-evict")

    # Differential test against OrderedDict over 5000 deterministic ops
    cap = 64
    dut = cls(cap)
    ref: OrderedDict[int, int] = OrderedDict()
    state = 1234567
    for step in range(5000):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        key = state % 120
        if step % 3 == 0:
            got = dut.get(key)
            if key in ref:
                ref.move_to_end(key, last=False)
                exp = ref[key]
            else:
                exp = -1
            if got != exp:
                raise CheckFailure(f"第 {step} 步 get({key}) 返回 {got}，期望 {exp}")
        else:
            val = step
            dut.put(key, val)
            if key in ref:
                ref[key] = val
                ref.move_to_end(key, last=False)
            else:
                if len(ref) == cap:
                    ref.popitem(last=True)
                ref[key] = val
                ref.move_to_end(key, last=False)
    _audit_links(dut, "5000-ops")
