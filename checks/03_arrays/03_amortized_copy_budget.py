"""Layer 2 check for l03_03_amortized_copy_budget."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def _ref_sim(n: int, strategy: str) -> dict[str, int]:
    cap = 4
    size = 0
    copies = 0
    resizes = 0
    for _ in range(n):
        if size == cap:
            copies += size
            resizes += 1
            cap = cap + 10 if strategy == "linear" else cap * 2
        size += 1
    return {"total_copies": copies, "resize_count": resizes, "final_capacity": cap}


def verify(mod, _target_path) -> None:
    fn = mod.simulate_appends
    for n in (0, 1, 4, 5, 16, 17, 100, 1000):
        for strategy in ("linear", "double"):
            got = fn(n, strategy)
            exp = _ref_sim(n, strategy)
            if got != exp:
                raise CheckFailure(
                    f"simulate_appends({n}, {strategy!r}) 返回 {got}",
                    f"期望：{exp}",
                )

    dbl_1000 = fn(1000, "double")
    lin_1000 = fn(1000, "linear")
    if dbl_1000["total_copies"] >= 2000:
        raise CheckFailure("倍增扩容在 n=1000 时总拷贝数应严格小于 2n")
    if lin_1000["total_copies"] < 20 * dbl_1000["total_copies"]:
        raise CheckFailure("定长扩容在 n=1000 时应远高于倍增扩容拷贝数")

    try:
        fn(10, "unknown")
        raise CheckFailure("未知 strategy 应抛出 ValueError")
    except ValueError:
        pass
