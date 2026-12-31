"""Layer 2 check for l02_01_step_counter."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def _sim_doubling(n: int) -> int:
    cnt = 0
    i = 1
    while i < n:
        cnt += 1
        i *= 2
    return cnt


def _sim_sqrt(n: int) -> int:
    cnt = 0
    i = 0
    while i * i < n:
        cnt += 1
        i += 1
    return cnt


def verify(mod, _target_path) -> None:
    for n in (0, 1, 2, 3, 4, 5, 8, 9, 15, 16, 17, 100, 101):
        if mod.steps_linear(n) != n:
            raise CheckFailure(f"steps_linear({n}) 错误，期望 {n}")
        exp_tri = n * (n - 1) // 2 if n > 1 else 0
        if mod.steps_triangle(n) != exp_tri:
            raise CheckFailure(
                f"steps_triangle({n}) 返回 {mod.steps_triangle(n)}，期望 {exp_tri}",
                "提示：j in range(i) 在第 i 轮执行 i 次，总和为 0+1+...+(n-1)。",
            )
        exp_dbl = _sim_doubling(n)
        if mod.steps_doubling(n) != exp_dbl:
            raise CheckFailure(
                f"steps_doubling({n}) 返回 {mod.steps_doubling(n)}，期望 {exp_dbl}",
                "提示：注意 n=0, 1, 16, 17 等边界（2 的幂前后差 1）。",
            )
        exp_sq = _sim_sqrt(n)
        if mod.steps_sqrt(n) != exp_sq:
            raise CheckFailure(
                f"steps_sqrt({n}) 返回 {mod.steps_sqrt(n)}，期望 {exp_sq}",
                "提示：注意完全平方数（如 n=9 仅执行 3 次）与非平方数（如 n=10 执行 4 次）。",
            )

    expected_cls = {
        "linear": "Theta(n)",
        "triangle": "Theta(n^2)",
        "doubling": "Theta(log n)",
        "sqrt": "Theta(sqrt(n))",
    }
    got_cls = mod.complexity_classes()
    if got_cls != expected_cls:
        raise CheckFailure(
            f"complexity_classes() 返回 {got_cls}",
            f"期望：{expected_cls}",
        )
