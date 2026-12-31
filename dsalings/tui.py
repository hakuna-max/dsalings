"""Rustlings v6-inspired interactive Watch TUI."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from .manifest import CourseMeta, Exercise
from .runner import RunResult, run_exercise
from .state import StateStore
from .terminal import (
    blue,
    bold,
    clear_screen,
    cyan,
    dim,
    green,
    read_key_nonblocking,
    red,
    render_progress_bar,
    yellow,
)
from .watcher import FileWatcher

_STAGE_LABELS = {
    "syntax": "语法错误",
    "ast_guard": "静态规范检查",
    "sample_tests": "示例断言（第 1 层）",
    "invariant_checks": "不变量与复杂度校验（第 2 层）",
    "timeout": "超时保护",
    "harness_error": "运行器错误",
    "passed": "通过",
}


def _truncate_output(text: str, max_lines: int = 16, max_chars: int = 1200) -> str:
    stripped = text.strip()
    if not stripped:
        return ""
    lines = stripped.splitlines()
    if len(lines) > max_lines:
        stripped = "\n".join(lines[:max_lines]) + f"\n...（其余 {len(lines) - max_lines} 行已省略）"
    if len(stripped) > max_chars:
        stripped = stripped[:max_chars] + "\n...（输出过长已截断）"
    return stripped


def _render_list_view(
    exercises: list[Exercise],
    state: StateStore,
    current_id: str,
) -> None:
    clear_screen()
    done_count = sum(1 for ex in exercises if state.is_done(ex.id))
    print(bold("题目进度清单（按讲次分组）"))
    print(render_progress_bar(done_count, len(exercises)))
    print()

    grouped: dict[str, list[tuple[int, Exercise]]] = {}
    for idx, ex in enumerate(exercises, start=1):
        grouped.setdefault(ex.lecture, []).append((idx, ex))

    for lecture, items in grouped.items():
        lec_done = sum(1 for _, ex in items if state.is_done(ex.id))
        header = f"── {lecture} ({lec_done}/{len(items)}) ──"
        print(bold(cyan(header)))
        for idx, ex in items:
            if state.is_done(ex.id):
                mark = green("✓")
            elif ex.id == current_id:
                mark = yellow("▶")
            else:
                mark = dim("○")
            tag = f"[{ex.kind_label}]"
            print(f"  {idx:>2}. {mark} {ex.id:<30} {tag:<10} {ex.title}")
        print()


def _prompt_jump(exercises: list[Exercise], state: StateStore, current_id: str) -> str | None:
    _render_list_view(exercises, state, current_id)
    try:
        raw = input(cyan("输入题号或题目 ID 跳转（直接回车返回）：")).strip()
    except (EOFError, KeyboardInterrupt):
        return None
    if not raw:
        return None
    if raw.isdigit():
        num = int(raw)
        if 1 <= num <= len(exercises):
            return exercises[num - 1].id
        return None
    for ex in exercises:
        if ex.id == raw:
            return ex.id
    return None


def _show_solution(repo_root: Path, exercise: Exercise, already_done: bool) -> None:
    clear_screen()
    if not already_done:
        print(yellow("本题尚未通过，确定要查看参考解吗？[y/N]"))
        try:
            ans = input("> ").strip().lower()
        except (EOFError, KeyboardInterrupt):
            return
        if ans not in ("y", "yes"):
            return
    sol_path = repo_root / exercise.solution
    print(bold(cyan(f"参考解：{exercise.solution}")))
    print(dim("─" * 64))
    if sol_path.exists():
        print(sol_path.read_text(encoding="utf-8"))
    else:
        print(red(f"未找到参考解文件：{sol_path}"))
    print(dim("─" * 64))
    try:
        input(dim("按回车键返回 Watch 界面..."))
    except (EOFError, KeyboardInterrupt):
        return


def _reset_file(repo_root: Path, exercise: Exercise, state: StateStore) -> tuple[bool, str]:
    proc = subprocess.run(
        ["git", "checkout", "--", exercise.path],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "未知错误").strip()
        return False, f"重置失败（请确认已初始化 Git 仓库且文件已提交）：{err}"
    state.reset_exercise(exercise.id)
    return True, f"已重置 {exercise.path} 并清除完成记录。"


def _render_screen(
    course: CourseMeta,
    exercises: list[Exercise],
    ex: Exercise,
    result: RunResult,
    state: StateStore,
    notice: str = "",
) -> None:
    clear_screen()
    done_count = sum(1 for item in exercises if state.is_done(item.id))
    print(bold(f"dsalings · {course.title}"))
    print(render_progress_bar(done_count, len(exercises)))
    print()

    status_badge = green("✓ 已通过") if result.passed else yellow("○ 待修复")
    print(
        f"{bold(ex.title)}  {dim(ex.id)}  "
        f"{cyan(f'[{ex.kind_label}]')}  {status_badge}"
    )
    print(
        f"  {dim('讲次')} {ex.lecture} · {dim('教材')} {ex.textbook_ref} · "
        f"{dim('模块')} {ex.module}"
    )
    print(f"  {dim('文件')} {bold(ex.path)}")
    print(f"  {dim('讲义')} {blue(ex.learn_url(course))}")
    print(f"  {dim('课件')} {dim(ex.slides_url(course))}")
    print(dim("─" * 68))

    out_text = _truncate_output(result.stdout)
    if out_text:
        print(bold("程序输出："))
        print(out_text)
        print()

    err_text = _truncate_output(result.stderr)
    if err_text:
        print(bold("标准错误："))
        print(err_text)
        print()

    if result.passed:
        print(green(bold(f"✓ 双层校验全部通过（{result.duration_ms} ms）")))
        print(f"  参考解：{cyan(ex.solution)}（可按 {bold('s')} 对比不变量与复杂度注释）")
        next_pending = state.first_pending(exercises)
        if next_pending is None:
            print(green(bold("恭喜，当前题库已全部完成。")))
        else:
            print(f"  按 {bold('n')} 进入下一题：{dim(next_pending.id)}")
    else:
        stage_label = _STAGE_LABELS.get(result.stage, result.stage)
        print(red(bold(f"✗ 未通过 · {stage_label}（{result.duration_ms} ms）")))
        if result.message:
            print(f"  {result.message}")
        if result.detail:
            print()
            for line in result.detail.splitlines():
                print(f"  {dim(line)}")

    revealed = state.revealed_count(ex.id)
    if revealed > 0 and ex.hints:
        print()
        print(bold(cyan(f"提示（已展开 {min(revealed, len(ex.hints))}/{len(ex.hints)}）：")))
        for idx in range(min(revealed, len(ex.hints))):
            print(f"  {yellow(f'[{idx + 1}]')} {ex.hints[idx]}")

    if notice:
        print()
        print(cyan(f"» {notice}"))

    print()
    print(dim("─" * 68))
    print(
        f"{bold('h')} 提示  {bold('n')} 下一题  {bold('l')} 列表  "
        f"{bold('r')} 重置  {bold('s')} 参考解  {bold('c')} 重测  {bold('q')} 退出"
    )
    print(dim("保存文件后自动重新评测..."))


def _next_exercise(exercises: list[Exercise], current_idx: int, state: StateStore) -> int:
    # Prefer the next pending exercise after current_idx, wrapping around.
    total = len(exercises)
    for offset in range(1, total + 1):
        cand = (current_idx + offset) % total
        if not state.is_done(exercises[cand].id):
            return cand
    return (current_idx + 1) % total


def run_watch_mode(
    repo_root: Path,
    course: CourseMeta,
    exercises: list[Exercise],
    state: StateStore,
    start_id: str | None = None,
) -> int:
    """Enter interactive Watch TUI loop."""
    if not exercises:
        print(red("题库为空，请检查 exercises.toml。"))
        return 1

    if not sys.stdin.isatty() or not sys.stdout.isatty():
        print("当前终端不是交互式 TTY，已跳过 Watch 模式。")
        print("请使用以下命令进行非交互式操作：")
        print("  python3 -m dsalings list")
        print("  python3 -m dsalings run <exercise-id>")
        print("  python3 -m dsalings verify")
        print("  python3 -m dsalings hint <exercise-id> --level 1")
        return 0

    id_to_idx = {ex.id: i for i, ex in enumerate(exercises)}
    if start_id is not None:
        if start_id not in id_to_idx:
            print(red(f"未找到题目：{start_id}"))
            return 1
        idx = id_to_idx[start_id]
    elif state.current_id and state.current_id in id_to_idx and not state.is_done(state.current_id):
        idx = id_to_idx[state.current_id]
    else:
        pending = state.first_pending(exercises)
        idx = id_to_idx[pending.id] if pending is not None else 0

    watcher = FileWatcher(repo_root / exercises[idx].path)
    notice = ""

    def evaluate_current() -> RunResult:
        ex = exercises[idx]
        state.set_current(ex.id)
        res = run_exercise(repo_root, ex)
        if res.passed:
            state.mark_done(ex.id)
        else:
            state.mark_pending(ex.id)
        return res

    result = evaluate_current()
    _render_screen(course, exercises, exercises[idx], result, state, notice)

    try:
        while True:
            ex = exercises[idx]
            if watcher.poll_changed():
                notice = "检测到文件保存，已自动重新评测。"
                result = evaluate_current()
                _render_screen(course, exercises, ex, result, state, notice)
                continue

            key = read_key_nonblocking(watcher.poll_interval)
            if key is None:
                continue

            notice = ""
            if key == "q":
                print("\n已退出 dsalings，进度已保存至 .dsalings-state.json。")
                return 0
            if key == "c":
                notice = "已手动重新评测。"
                result = evaluate_current()
                _render_screen(course, exercises, ex, result, state, notice)
            elif key == "h":
                if not ex.hints:
                    notice = "本题暂无提示。"
                elif state.revealed_count(ex.id) >= len(ex.hints):
                    notice = "全部提示已展开。"
                else:
                    lvl = state.reveal_next_hint(ex.id, len(ex.hints))
                    notice = f"已展开提示 {lvl}/{len(ex.hints)}。"
                _render_screen(course, exercises, ex, result, state, notice)
            elif key == "n":
                if not result.passed:
                    notice = "当前题尚未通过；如需跳转其他题目，请按 l 打开列表。"
                    _render_screen(course, exercises, ex, result, state, notice)
                else:
                    idx = _next_exercise(exercises, idx, state)
                    watcher.reset(repo_root / exercises[idx].path)
                    result = evaluate_current()
                    _render_screen(course, exercises, exercises[idx], result, state, notice)
            elif key == "l":
                chosen = _prompt_jump(exercises, state, ex.id)
                if chosen and chosen in id_to_idx:
                    idx = id_to_idx[chosen]
                    watcher.reset(repo_root / exercises[idx].path)
                    result = evaluate_current()
                    notice = f"已跳转到 {chosen}。"
                _render_screen(course, exercises, exercises[idx], result, state, notice)
            elif key == "s":
                _show_solution(repo_root, ex, result.passed)
                _render_screen(course, exercises, ex, result, state, notice)
            elif key == "r":
                ok, msg = _reset_file(repo_root, ex, state)
                notice = msg
                if ok:
                    watcher.reset(repo_root / ex.path)
                    result = evaluate_current()
                _render_screen(course, exercises, ex, result, state, notice)
    except KeyboardInterrupt:
        print("\n已退出 dsalings，进度已保存至 .dsalings-state.json。")
        return 0
