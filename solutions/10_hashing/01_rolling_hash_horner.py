"""参考解：L10 · 多项式滚动哈希（Horner 法则）

时间复杂度：polynomial_hash 为 O(L)；rolling_hashes 为 O(n)。
空间复杂度：rolling_hashes 输出列表 O(n - window + 1)，辅助空间 O(1)。
"""


def polynomial_hash(s: str, base: int = 31, mod: int = 1_000_000_007) -> int:
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % mod
    return h


def rolling_hashes(
    text: str,
    window: int,
    base: int = 31,
    mod: int = 1_000_000_007,
) -> list[int]:
    n = len(text)
    if window <= 0 or window > n:
        return []
    high_pow = pow(base, window - 1, mod)
    h = 0
    for i in range(window):
        h = (h * base + ord(text[i])) % mod
    result = [h]
    for i in range(window, n):
        old = ord(text[i - window])
        new = ord(text[i])
        h = ((h - old * high_pow) * base + new) % mod
        result.append(h)
    return result


if __name__ == "__main__":
    assert polynomial_hash("") == 0
    assert polynomial_hash("ab") == (ord("a") * 31 + ord("b")) % 1_000_000_007
    hs = rolling_hashes("ababa", 3)
    assert hs == [polynomial_hash("aba"), polynomial_hash("bab"), polynomial_hash("aba")]
    assert hs[0] == hs[2]
    print("示例断言通过。")
