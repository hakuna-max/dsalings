"""Layer 2 check for l11_05_dual_heap_median."""

from __future__ import annotations

import statistics

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    mf = mod.MedianFinder()
    try:
        mf.find_median()
        raise CheckFailure("空 MedianFinder 调用 find_median() 应抛出 ValueError")
    except ValueError:
        pass

    seen: list[int] = []
    state = 987654
    for step in range(400):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        num = (state % 2001) - 1000
        mf.add_num(num)
        seen.append(num)
        if abs(len(mf._low) - len(mf._high)) > 1:
            raise CheckFailure(
                f"第 {step} 步双堆规模差超过 1：len(_low)={len(mf._low)}, len(_high)={len(mf._high)}"
            )
        if mf._low and mf._high and (-mf._low[0] > mf._high[0]):
            raise CheckFailure("双堆顶有序不变量被破坏：-_low[0] > _high[0]")
        got = mf.find_median()
        exp = float(statistics.median(seen))
        if abs(got - exp) > 1e-9:
            raise CheckFailure(f"第 {step} 步中位数返回 {got}，期望 {exp}")
