"""Command-line interface for dsalings."""

from __future__ import annotations

import argparse
import subprocess
from pathlib import Path

from . import __version__
from .manifest import CourseMeta, Exercise, load_manifest
from .runner import run_exercise
from .state import StateStore
from .terminal import bold, cyan, dim, green, init_terminal, red, render_progress_bar, yellow
from .tui import _STAGE_LABELS, run_watch_mode


def _find_repo_root() -> Path:
    cwd = Path.cwd().resolve()
    if (cwd / "exercises.toml").exists():
        return cwd
    pkg_root = Path(__file__).resolve().parent.parent
    if (pkg_root / "exercises.toml").exists():
        return pkg_root
    return cwd


def _resolve_exercise(
    exercises: list[Exercise],
    state: StateStore,
    exercise_id: str | None,
) -> Exercise | None:
    if exercise_id:
        for ex in exercises:
            if ex.id == exercise_id:
                return ex
        return None
    if state.current_id:
        for ex in exercises:
            if ex.id == state.current_id:
                return ex
    return state.first_pending(exercises) or (exercises[0] if exercises else None)


def _cmd_list(exercises: list[Exercise], state: StateStore) -> int:
    done = sum(1 for ex in exercises if state.is_done(ex.id))
    print(bold("dsalings 题目清单"))
    print(render_progress_bar(done, len(exercises)))
    print()

    grouped: dict[str, list[tuple[int, Exercise]]] = {}
    for idx, ex in enumerate(exercises, start=1):
        grouped.setdefault(ex.lecture, []).append((idx, ex))

    for lecture, items in grouped.items():
        lec_done = sum(1 for _, ex in items if state.is_done(ex.id))
        print(bold(cyan(f"── {lecture} ({lec_done}/{len(items)}) ──")))
        for idx, ex in items:
            mark = green("✓") if state.is_done(ex.id) else dim("○")
            print(f"  {idx:>2}. {mark} {ex.id:<30} [{ex.kind_label:<6}] {ex.title}")
        print()
    return 0


def _cmd_run(
    repo_root: Path,
    course: CourseMeta,
    exercises: list[Exercise],
    state: StateStore,
    exercise_id: str,
) -> int:
    ex = _resolve_exercise(exercises, state, exercise_id)
    if ex is None:
        print(red(f"未找到题目：{exercise_id}"))
        return 1

    res = run_exercise(repo_root, ex)
    print(f"{bold(ex.title)} ({dim(ex.id)}) · {ex.lecture} · 教材 {ex.textbook_ref}")
    print(f"讲义：{ex.learn_url(course)}")
    print(f"课件：{ex.slides_url(course)}")
    print(dim("─" * 64))
    if res.stdout.strip():
        print(res.stdout.strip())
        print()
    if res.passed:
        state.mark_done(ex.id)
        print(green(bold(f"✓ 通过（{res.duration_ms} ms）")))
        print(f"参考解：{ex.solution}")
        return 0
    state.mark_pending(ex.id)
    stage_label = _STAGE_LABELS.get(res.stage, res.stage)
    print(red(bold(f"✗ 未通过 · {stage_label}（{res.duration_ms} ms）")))
    if res.message:
        print(f"  {res.message}")
    if res.detail:
        print()
        for line in res.detail.splitlines():
            print(f"  {line}")
    return 1


def _cmd_verify(repo_root: Path, exercises: list[Exercise], state: StateStore) -> int:
    passed = 0
    failed = 0
    for idx, ex in enumerate(exercises, start=1):
        res = run_exercise(repo_root, ex)
        if res.passed:
            state.mark_done(ex.id)
            passed += 1
            print(f"{idx:>2}/{len(exercises)} {green('PASS')} {ex.id:<30} ({res.duration_ms} ms)")
        else:
            state.mark_pending(ex.id)
            failed += 1
            stage_label = _STAGE_LABELS.get(res.stage, res.stage)
            print(f"{idx:>2}/{len(exercises)} {red('FAIL')} {ex.id:<30} [{stage_label}] {res.message}")
    print()
    print(render_progress_bar(passed, len(exercises)))
    return 0 if failed == 0 else 1


def _cmd_hint(
    exercises: list[Exercise],
    state: StateStore,
    exercise_id: str | None,
    level: int | None,
) -> int:
    ex = _resolve_exercise(exercises, state, exercise_id)
    if ex is None:
        print(red(f"未找到题目：{exercise_id or '(无)'}"))
        return 1
    if not ex.hints:
        print(yellow(f"{ex.id} 暂无提示。"))
        return 0
    if level is None:
        count = state.reveal_next_hint(ex.id, len(ex.hints))
    else:
        count = max(1, min(level, len(ex.hints)))
    print(bold(f"{ex.title}（{ex.id}）· 提示 1..{count}/{len(ex.hints)}"))
    for idx in range(count):
        print(f"  {yellow(f'[{idx + 1}]')} {ex.hints[idx]}")
    return 0


def _cmd_solution(
    repo_root: Path,
    exercises: list[Exercise],
    state: StateStore,
    exercise_id: str | None,
) -> int:
    ex = _resolve_exercise(exercises, state, exercise_id)
    if ex is None:
        print(red(f"未找到题目：{exercise_id or '(无)'}"))
        return 1
    sol_path = repo_root / ex.solution
    if not sol_path.exists():
        print(red(f"未找到参考解文件：{sol_path}"))
        return 1
    print(bold(cyan(f"# 参考解：{ex.solution}")))
    print(sol_path.read_text(encoding="utf-8"), end="")
    return 0


def _cmd_reset(
    repo_root: Path,
    exercises: list[Exercise],
    state: StateStore,
    exercise_id: str,
) -> int:
    ex = _resolve_exercise(exercises, state, exercise_id)
    if ex is None:
        print(red(f"未找到题目：{exercise_id}"))
        return 1
    proc = subprocess.run(
        ["git", "checkout", "--", ex.path],
        cwd=str(repo_root),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        check=False,
    )
    if proc.returncode != 0:
        err = (proc.stderr or proc.stdout or "未知错误").strip()
        print(red(f"重置失败（请确认已初始化 Git 仓库且文件已提交）：{err}"))
        return 1
    state.reset_exercise(ex.id)
    print(green(f"已重置 {ex.path} 并清除完成记录。"))
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="dsalings",
        description="中国石油大学经济管理学院《数据结构与算法》课程本地互动练习工具",
    )
    parser.add_argument("--version", action="version", version=f"dsalings {__version__}")
    parser.add_argument("--exercise", help="Watch 模式下从指定题目 ID 开始")

    sub = parser.add_subparsers(dest="command")

    p_watch = sub.add_parser("watch", help="进入 Watch 交互模式（默认）")
    p_watch.add_argument("--exercise", dest="watch_exercise", help="从指定题目 ID 开始")

    p_run = sub.add_parser("run", help="运行单道题目的双层校验")
    p_run.add_argument("id", help="题目 ID")

    sub.add_parser("verify", help="批量运行全部题目并输出汇总")
    sub.add_parser("list", help="查看全部题目与进度")

    p_hint = sub.add_parser("hint", help="查看指定题目的渐进提示")
    p_hint.add_argument("id", nargs="?", help="题目 ID（默认当前题）")
    p_hint.add_argument("--level", type=int, choices=[1, 2, 3], help="展开到第几级提示")

    p_sol = sub.add_parser("solution", help="打印指定题目的参考解")
    p_sol.add_argument("id", nargs="?", help="题目 ID（默认当前题）")

    p_reset = sub.add_parser("reset", help="通过 git checkout 重置练习文件")
    p_reset.add_argument("id", help="题目 ID")

    return parser


def main(argv: list[str] | None = None) -> int:
    init_terminal()
    parser = build_parser()
    args = parser.parse_args(argv)

    repo_root = _find_repo_root()
    course, exercises = load_manifest(repo_root)
    state = StateStore(repo_root)

    cmd = args.command
    if cmd is None or cmd == "watch":
        start_id = getattr(args, "watch_exercise", None) or args.exercise
        return run_watch_mode(repo_root, course, exercises, state, start_id=start_id)
    if cmd == "list":
        return _cmd_list(exercises, state)
    if cmd == "run":
        return _cmd_run(repo_root, course, exercises, state, args.id)
    if cmd == "verify":
        return _cmd_verify(repo_root, exercises, state)
    if cmd == "hint":
        return _cmd_hint(exercises, state, args.id, args.level)
    if cmd == "solution":
        return _cmd_solution(repo_root, exercises, state, args.id)
    if cmd == "reset":
        return _cmd_reset(repo_root, exercises, state, args.id)

    parser.print_help()
    return 1
