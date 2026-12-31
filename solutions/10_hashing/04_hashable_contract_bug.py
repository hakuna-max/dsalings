"""参考解：L10 · 遵守 __eq__ / __hash__ 与不可变性契约的字典键

使用 @dataclass(frozen=True) 保证不可变（修改属性自动抛 FrozenInstanceError，其为 AttributeError 子类），
在 __post_init__ 中归一化大小写，使 __eq__ 与 __hash__ 基于完全相同的不可变元组。
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class OrderKey:
    symbol: str
    price_cents: int
    side: str

    def __post_init__(self) -> None:
        object.__setattr__(self, "symbol", self.symbol.upper())
        object.__setattr__(self, "side", self.side.upper())


if __name__ == "__main__":
    k1 = OrderKey("aapl", 18500, "buy")
    k2 = OrderKey("AAPL", 18500, "BUY")
    assert k1 == k2
    assert hash(k1) == hash(k2)
    book = {k1: 100}
    assert book[k2] == 100
    print("示例断言通过！")
