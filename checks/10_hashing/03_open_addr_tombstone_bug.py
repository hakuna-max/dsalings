"""Layer 2 check for l10_03_open_addr_tombstone_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    t = mod.OpenAddressingTable(8)
    # Forced linear-probing collision chain: 1, 9, 17 all hash to slot 1 mod 8
    t.put(1, "a")
    t.put(9, "b")
    t.put(17, "c")
    assert t.delete(9) is True
    if t.get(17) != "c":
        raise CheckFailure(
            "删除探测链中间键 9 后无法找到后续键 17",
            "删除时请将槽位设为 _TOMBSTONE（不可置 None 截断探测链）。",
        )
    # Updating existing key further down the chain must NOT duplicate it into the tombstone
    t.put(17, "c_updated")
    if len(t) != 2 or t.get(17) != "c_updated":
        raise CheckFailure("更新探测链后方已存在键时发生了重复插入或丢失")
    assert t.delete(1) is True
    assert t.get(17) == "c_updated"
    assert len(t) == 1

    # Rehash stress test with many insert/delete cycles (clears tombstones)
    ref: dict[int, int] = {17: -1}
    t.put(17, -1)
    for i in range(150):
        t.put(i, i * 3)
        ref[i] = i * 3
        if i % 3 == 0:
            t.delete(i)
            ref.pop(i, None)
    assert len(t) == len(ref)
    for k, v in ref.items():
        assert t.get(k) == v
    # Verify no tombstones linger immediately after checking deleted keys are None
    for i in range(0, 150, 3):
        assert t.get(i) is None
