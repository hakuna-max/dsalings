"""[填空] L10 · 补全多项式滚动哈希（Horner 法则）

讲次：L10 · 教材：6.5.1–6.5.3
讲义：https://learn.hakuna.work/courses/dsa/nodes/d02-integer-and-string-hash-functions

要求：
1. polynomial_hash(s, base=31, mod=1_000_000_007) -> int：
   使用 Horner 法则计算 H(s) = (sum_{i=0}^{L-1} ord(s[i]) * base^{L-1-i}) % mod（空串返回 0）。
2. rolling_hashes(text, window, base=31, mod=1_000_000_007) -> list[int]：
   在 O(len(text)) 时间内滑动计算 text 每个长度为 window 的连续子串的上述哈希值。
   当 window <= 0 或 window > len(text) 时返回 []。
"""


def polynomial_hash(s: str, base: int = 31, mod: int = 1_000_000_007) -> int:
    # TODO: 使用 Horner 法则逐字符更新 h = (h * base + ord(ch)) % mod
    raise NotImplementedError("请补全 polynomial_hash")


def rolling_hashes(
    text: str,
    window: int,
    base: int = 31,
    mod: int = 1_000_000_007,
) -> list[int]:
    # TODO: 先算首窗，再 O(1) 滚动去除最高位并纳入新字符
    raise NotImplementedError("请补全 rolling_hashes")


if __name__ == "__main__":
    assert polynomial_hash("") == 0
    assert polynomial_hash("ab") == (ord("a") * 31 + ord("b")) % 1_000_000_007
    hs = rolling_hashes("ababa", 3)
    assert hs == [polynomial_hash("aba"), polynomial_hash("bab"), polynomial_hash("aba")]
    assert hs[0] == hs[2]
    print("示例断言通过！")
