"""Layer 2 check for l10_04_hashable_contract_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    cls = mod.OrderKey
    k1 = cls("aapl", 18500, "buy")
    k2 = cls("AAPL", 18500, "BUY")
    k3 = cls("AaPl", 18500, "Buy")
    k_diff = cls("AAPL", 18501, "BUY")

    if not (k1 == k2 == k3):
        raise CheckFailure("忽略大小写相等的 OrderKey 应满足 k1 == k2 == k3")
    if not (hash(k1) == hash(k2) == hash(k3)):
        raise CheckFailure(
            "相等对象哈希值不一致，违反 Python 可哈希契约",
            "请确保 __hash__ 使用与 __eq__ 完全相同的归一化字段。",
        )
    assert k1 != k_diff
    assert k1 != ("AAPL", 18500, "BUY")

    book = {k1: 50}
    assert book[k2] == 50
    book[k3] = 80
    assert len(book) == 1 and book[k1] == 80
    assert len({k1, k2, k3, k_diff}) == 2

    # Immutability check: mutating key attributes must fail with AttributeError
    for attr, val in (("symbol", "MSFT"), ("price_cents", 999), ("side", "SELL")):
        try:
            setattr(k1, attr, val)
            raise CheckFailure(
                f"OrderKey.{attr} 允许被原地修改，可能导致字典键定位失效",
                "请使用 @dataclass(frozen=True) 或覆写 __setattr__ 保证键对象不可变。",
            )
        except AttributeError:
            pass
