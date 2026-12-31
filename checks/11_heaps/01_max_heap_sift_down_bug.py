"""Layer 2 check for l11_01_max_heap_sift_down_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure
from checks._lib.invariants import assert_max_heap


def verify(mod, _target_path) -> None:
    h = mod.MaxHeap()
    for method in ("pop", "peek"):
        try:
            getattr(h, method)()
            raise CheckFailure(f"空堆 {method}() 应抛出 IndexError")
        except IndexError:
            pass

    vals = [15, 3, 27, 9, 42, 18, 31, 42, 7, 0, -5, 19, 100, 1]
    for v in vals:
        h.push(v)
        assert_max_heap(h._data, f"push({v})")

    popped = []
    while len(h) > 0:
        assert h.peek() == h._data[0]
        popped.append(h.pop())
        assert_max_heap(h._data, "after-pop")

    exp = sorted(vals, reverse=True)
    if popped != exp:
        raise CheckFailure(
            f"弹出序列为 {popped}，期望降序 {exp}",
            "下沉时必须在左右孩子中选择较大者与父节点交换。",
        )
