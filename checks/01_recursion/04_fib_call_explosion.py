"""Layer 2 check for l01_04_fib_call_explosion."""

from __future__ import annotations

from checks._lib.counters import CallTracker
from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.fib_memo
    assert fn(0) == 0
    assert fn(1) == 1
    assert fn(2) == 1
    assert fn(10) == 55

    # Check call budget before testing n=35 so naive exponential code fails fast
    with CallTracker(mod, "fib_memo") as ct:
        val = mod.fib_memo(15)
        if val != 610:
            raise CheckFailure(f"fib_memo(15) 返回 {val}，期望 610")
        if ct.calls > 31:
            raise CheckFailure(
                f"n=15 时 fib_memo 被调用了 {ct.calls} 次（上限 31 次）",
                "未生效记忆化会导致指数级重叠子问题重算。请将 memo 字典透传到递归调用中。",
            )

    with CallTracker(mod, "fib_memo") as ct2:
        val30 = mod.fib_memo(30)
        if val30 != 832040:
            raise CheckFailure(f"fib_memo(30) 返回 {val30}，期望 832040")
        if ct2.calls > 61:
            raise CheckFailure(
                f"n=30 时 fib_memo 被调用了 {ct2.calls} 次（上限 61 次）",
                "请确保记忆化字典在调用内正确初始化且不共享陈旧默认参数。",
            )

    assert mod.fib_memo(35) == 9227465
