"""Layer 2 check for quiz_d_hash_heap."""

from __future__ import annotations

from checks._lib.diagnostics import CheckFailure


def verify(mod, _target_path) -> None:
    s = mod.AlertScheduler()
    try:
        s.pop_most_severe()
        raise CheckFailure("空调度器 pop_most_severe() 应抛出 IndexError")
    except IndexError:
        pass

    s.upsert("b", 5)
    s.upsert("a", 5)
    s.upsert("c", 9)
    s.upsert("c", 2)  # downgrade must NOT let stale 9 pop!
    assert len(s) == 3
    assert s.pop_most_severe() == ("a", 5)
    assert s.pop_most_severe() == ("b", 5)
    assert s.pop_most_severe() == ("c", 2)
    assert len(s) == 0

    # Differential test over 2000 mixed operations
    dut = mod.AlertScheduler()
    ref: dict[str, int] = {}
    state = 424242
    for step in range(2000):
        state = (state * 1103515245 + 12345) & 0x7FFFFFFF
        aid = f"alert_{state % 60:02d}"
        op = step % 5
        if op in (0, 1, 2):
            sev = (state >> 8) % 20
            dut.upsert(aid, sev)
            ref[aid] = sev
        elif op == 3:
            assert dut.remove(aid) == (aid in ref)
            ref.pop(aid, None)
        else:
            if not ref:
                try:
                    dut.pop_most_severe()
                    raise CheckFailure("空调度器应抛出 IndexError")
                except IndexError:
                    pass
            else:
                exp_aid, exp_sev = min(ref.items(), key=lambda kv: (-kv[1], kv[0]))
                got = dut.pop_most_severe()
                if got != (exp_aid, exp_sev):
                    raise CheckFailure(
                        f"第 {step} 步弹出 {got}，期望 {(exp_aid, exp_sev)}",
                        "请确保跳过已删除或优先级已变更的过期堆项。",
                    )
                del ref[exp_aid]
        if len(dut) != len(ref):
            raise CheckFailure(f"第 {step} 步活跃告警数 len={len(dut)} 与期望 {len(ref)} 不一致")
