"""[改错] L10 · 修复自定义键类违反 __eq__/__hash__ 契约

讲次：L10 · 教材：6.6.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/d10-python-hashability-and-immutability

要求：
修复 OrderKey(symbol, price_cents, side)，满足 Python 可哈希契约：
1. symbol 与 side 忽略大小写（如 OrderKey("aapl", 100, "buy") == OrderKey("AAPL", 100, "BUY")）。
2. 相等对象必须具有相同的 hash() 值，可安全作为 dict / set 的键。
3. 字段必须不可变（尝试修改 k.symbol / k.price_cents / k.side 应抛出 AttributeError）。
"""

from __future__ import annotations


class OrderKey:
    def __init__(self, symbol: str, price_cents: int, side: str) -> None:
        # TODO: 1) 未归一化大小写且允许原地修改属性；2) __eq__ 与 __hash__ 不一致！
        self.symbol = symbol
        self.price_cents = price_cents
        self.side = side

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, OrderKey):
            return NotImplemented
        return (
            self.symbol.upper() == other.symbol.upper()
            and self.price_cents == other.price_cents
            and self.side.upper() == other.side.upper()
        )

    def __hash__(self) -> int:
        return hash((self.symbol, self.price_cents, self.side))


if __name__ == "__main__":
    k1 = OrderKey("aapl", 18500, "buy")
    k2 = OrderKey("AAPL", 18500, "BUY")
    assert k1 == k2
    assert hash(k1) == hash(k2)
    book = {k1: 100}
    assert book[k2] == 100
    print("示例断言通过！")
