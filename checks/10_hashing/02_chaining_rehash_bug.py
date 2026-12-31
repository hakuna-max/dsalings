"""Layer 2 check for l10_02_chaining_rehash_bug."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    ht = mod.ChainingHashTable(8)
    for i in range(200):
        ht.put(f"key_{i}", i * 10)
    if len(ht) != 200:
        raise CheckFailure(f"插入 200 个键后 len={len(ht)}，期望 200")
    if len(ht) / ht.capacity > 0.75:
        raise CheckFailure(f"负载因子 {len(ht) / ht.capacity:.2f} 超过 0.75")

    # Audit every key sits in the bucket dictated by current capacity
    for b_idx, bucket in enumerate(ht._buckets):
        for k, _ in bucket:
            exp_idx = hash(k) % ht.capacity
            if exp_idx != b_idx:
                raise CheckFailure(
                    f"键 {k!r} 滞留在旧桶 {b_idx}，按当前容量 {ht.capacity} 应位于桶 {exp_idx}",
                    "扩容 _rehash 必须重建桶数组并对旧键重新计算桶下标。",
                )

    for i in range(200):
        got = ht.get(f"key_{i}")
        if got != i * 10:
            raise CheckFailure(f"get('key_{i}') 返回 {got}，期望 {i * 10}")

    # Update & delete checks
    ht.put("key_10", 999)
    assert len(ht) == 200 and ht.get("key_10") == 999
    assert ht.delete("key_10") is True
    assert ht.delete("key_10") is False
    assert len(ht) == 199 and ht.get("key_10") is None
