"""Layer 2 check for l02_03_master_theorem_classifier."""

from __future__ import annotations

import math

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    fn = mod.classify_master
    cases = [
        (1, 2, 0, "case2"),             # 二分查找 T(n)=T(n/2)+O(1)
        (2, 2, 1, "case2"),             # 归并排序
        (8, 2, 2, "case1"),             # 朴素矩阵乘法 O(n^3)
        (7, 2, 2, "case1"),             # Strassen 矩阵乘法
        (9, 3, 2, "case2"),             # 临界点 log_3(9)=2
        (9, 3, 2.0001, "case3"),        # 略超临界点
        (3, 4, 1, "case3"),             # log_4(3) < 1
        (2, 4, 0.5, "case2"),           # log_4(2) = 0.5（浮点精确容差）
        (4, 8, 2 / 3, "case2"),         # log_8(4) = 2/3（检验浮点容差）
        (1, 2, 1, "case3"),
        (0.5, 2, 1, "invalid"),         # a < 1
        (2, 1, 1, "invalid"),           # b == 1
        (2, 0.5, 1, "invalid"),         # b < 1
        (2, 2, -0.5, "invalid"),        # d < 0
        (3, 2, math.log(3, 2), "case2"),
    ]
    for a, b, d, exp in cases:
        got = fn(a, b, d)
        if got != exp:
            raise CheckFailure(
                f"classify_master({a}, {b}, {d}) 返回 {got!r}，期望 {exp!r}",
                "提示：检查参数范围（a>=1, b>1, d>=0）与浮点比较容差 eps=1e-9。",
            )
