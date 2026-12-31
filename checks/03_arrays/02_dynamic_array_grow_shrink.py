"""Layer 2 check for l03_02_dynamic_array_grow_shrink."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    da = mod.DynamicArray()
    if da.capacity != 4 or len(da) != 0:
        raise CheckFailure("初始状态应满足 capacity=4, len=0")

    try:
        da.pop()
        raise CheckFailure("空数组 pop() 应抛出 IndexError")
    except IndexError:
        pass

    # Grow to 64
    for i in range(33):
        da.append(i)
    if da.capacity != 64:
        raise CheckFailure(f"插入 33 个元素后 capacity 应为 64，实际为 {da.capacity}")
    for i in range(33):
        if da[i] != i:
            raise CheckFailure(f"元素 da[{i}]={da[i]} 与期望 {i} 不符")

    # Pop down to 17 (still > 64 // 4 = 16 -> no shrink)
    for expected in range(32, 16, -1):
        assert da.pop() == expected
    if da.capacity != 64:
        raise CheckFailure(f"len=17, cap=64 时不应缩容，实际 cap={da.capacity}")

    # Pop one more -> len=16 == 64 // 4 -> shrink to 32
    assert da.pop() == 16
    if da.capacity != 32:
        raise CheckFailure(
            f"len=16（恰为 64 的 1/4）时应缩容至 32，实际 cap={da.capacity}",
            "请检查条件：self._capacity > MIN_CAPACITY and self._size <= self._capacity // 4。",
        )

    # Thrashing guard: alternating append/pop at boundary must NOT change capacity
    orig_resize = da._resize
    resize_calls = 0

    def counting_resize(new_cap: int) -> None:
        nonlocal resize_calls
        resize_calls += 1
        orig_resize(new_cap)

    da._resize = counting_resize
    for k in range(50):
        da.append(k)
        da.pop()
    if resize_calls != 0:
        raise CheckFailure(
            f"在边界交替 append/pop 触发了 {resize_calls} 次扩容/缩容（存在抖动）",
            "1/4 迟滞缩容的目的就是消除 1/2 阈值处的交替抖动。",
        )

    # Drain all -> capacity must never drop below MIN_CAPACITY (4)
    while len(da) > 0:
        da.pop()
    if da.capacity != 4:
        raise CheckFailure(f"清空后容量应保持最小值 4，实际为 {da.capacity}")
