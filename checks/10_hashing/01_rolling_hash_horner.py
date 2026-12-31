"""Layer 2 check for l10_01_rolling_hash_horner."""

from __future__ import annotations

import time

from checks._lib.diagnostics import CheckFailure


def _ref_poly(s: str, base: int, mod: int) -> int:
    h = 0
    for ch in s:
        h = (h * base + ord(ch)) % mod
    return h


def verify(mod, _target_path) -> None:
    ph = mod.polynomial_hash
    rh = mod.rolling_hashes

    assert ph("") == 0
    for s in ("a", "abc", "hello", "数据结构"):
        if ph(s, 131, 1_000_000_009) != _ref_poly(s, 131, 1_000_000_009):
            raise CheckFailure(f"polynomial_hash({s!r}) 结果与 Horner 公式不符")

    assert rh("abc", 0) == []
    assert rh("abc", -2) == []
    assert rh("abc", 4) == []
    assert rh("abc", 3) == [_ref_poly("abc", 31, 1_000_000_007)]

    text = "abracadabra_abracadabra"
    got = rh(text, 5, base=131, mod=1_000_000_007)
    exp = [_ref_poly(text[i : i + 5], 131, 1_000_000_007) for i in range(len(text) - 4)]
    if got != exp:
        raise CheckFailure(
            "rolling_hashes 输出与逐子串 polynomial_hash 结果不一致",
            "请检查滚动公式：h = ((h - ord(old) * pow(base, window - 1, mod)) * base + ord(new)) % mod。",
        )

    # Large O(n) sliding window performance test (rejects O(n * window) recomputation)
    big_text = ("abcdefg1234567890" * 3000)[:50000]
    t0 = time.monotonic()
    big_out = rh(big_text, 5000)
    elapsed = time.monotonic() - t0
    if len(big_out) != 45001:
        raise CheckFailure("大规模 rolling_hashes 输出长度错误")
    if big_out[0] != _ref_poly(big_text[:5000], 31, 1_000_000_007):
        raise CheckFailure("大规模 rolling_hashes 首窗值错误")
    if big_out[-1] != _ref_poly(big_text[-5000:], 31, 1_000_000_007):
        raise CheckFailure("大规模 rolling_hashes 末窗值错误")
    if elapsed > 0.35:
        raise CheckFailure(f"50000 长字符串滚动哈希耗时 {elapsed:.3f}s，请使用 O(1) 滑动更新而非每窗重算")
