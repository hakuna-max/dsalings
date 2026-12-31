"""Layer 2 check for l05_02_rpn_operand_order_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.eval_rpn
    cases = [
        (["42"], 42),
        (["10", "3", "-"], 7),
        (["3", "10", "-"], -7),
        (["4", "13", "5", "/", "+"], 6),
        (["-7", "2", "/"], -3),
        (["7", "-2", "/"], -3),
        (["-7", "-2", "/"], 3),
        (["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"], 22),
    ]
    for toks, exp in cases:
        got = fn(toks)
        if got != exp:
            raise CheckFailure(
                f"eval_rpn({toks}) 返回 {got}，期望 {exp}",
                "请检查先弹 rhs 再弹 lhs，并使用 int(lhs / rhs) 向零截断。",
            )

    for bad in ([], ["1", "2"]):
        try:
            fn(bad)
            raise CheckFailure(f"非法表达式 {bad} 应抛出 ValueError")
        except ValueError:
            pass
