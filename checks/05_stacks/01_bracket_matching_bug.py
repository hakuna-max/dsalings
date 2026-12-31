"""Layer 2 check for l05_01_bracket_matching_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.is_valid_brackets
    cases = [
        ("", True),
        ("plain text", True),
        ("()", True),
        ("()[]{}", True),
        ("{[()()]}", True),
        ("f(x) = [a + {b - (c)}]", True),
        (")", False),
        ("]", False),
        ("}", False),
        ("(", False),
        ("(((", False),
        ("(()", False),
        ("())", False),
        ("([)]", False),
        ("{[(])}", False),
        ("][", False),
    ]
    for s, exp in cases:
        got = fn(s)
        if got is not exp:
            raise CheckFailure(
                f"is_valid_brackets({s!r}) 返回 {got!r}，期望 {exp!r}",
                "请检查空栈遇右括号、类型错配与循环结束时栈非空三种情况。",
            )

    deep_ok = "(" * 500 + "[" * 500 + "]" * 500 + ")" * 500
    assert fn(deep_ok) is True
    assert fn(deep_ok + "(") is False
    assert fn(deep_ok + ")") is False
