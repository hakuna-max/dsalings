"""Layer 2 check for l02_02_asymptotic_order."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    expected = ["1", "log n", "n", "n log n", "n^2", "2^n", "n!"]
    got = mod.rank_growth_rates()
    if got != expected:
        raise CheckFailure(
            f"增长阶排序错误：{got}",
            f"正确顺序（慢到快）：{expected}",
        )

    ns = [16, 64, 256, 1024, 4096]
    cases = [
        ("n log n vs n^2", lambda n: n * math.log2(n), lambda n: n * n, "o"),
        ("5n^2 + 100n vs 0.2n^2", lambda n: 5 * n * n + 100 * n, lambda n: 0.2 * n * n, "Theta"),
        ("log2(n) vs ln(n)", lambda n: math.log2(n), lambda n: math.log(n), "Theta"),
        ("n^1.5 vs n log n", lambda n: n**1.5, lambda n: n * math.log2(n), "omega"),
        ("log n vs sqrt(n)", lambda n: math.log2(n), lambda n: math.sqrt(n), "o"),
        ("n^2 vs n", lambda n: n * n, lambda n: n, "omega"),
    ]
    for label, f, g, exp in cases:
        res = mod.compare_asymptotic(f, g, ns)
        if res != exp:
            raise CheckFailure(
                f"[{label}] compare_asymptotic 返回 {res!r}，期望 {exp!r}",
                "提示：检查比值 r(n)=f(n)/g(n) 随 n 增大是趋近 0、趋于正常数还是发散。",
            )
