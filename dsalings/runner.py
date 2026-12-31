"""Isolated subprocess runner for two-layer DSA exercise verification."""

from __future__ import annotations

import json
import os
import subprocess
import sys
import time
from dataclasses import dataclass
from pathlib import Path

from .manifest import Exercise

_RESULT_MARKER = "__DSALINGS_RESULT__:"

_HARNESS_SOURCE = r"""
import contextlib
import importlib.util
import io
import json
import runpy
import sys
from pathlib import Path

MARKER = "__DSALINGS_RESULT__:"

def emit(payload):
    out = sys.__stdout__
    out.write("\n" + MARKER + json.dumps(payload, ensure_ascii=False) + "\n")
    out.flush()

def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, str(path))
    if spec is None or spec.loader is None:
        raise ImportError(f"无法加载模块：{path}")
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod

def main():
    repo_root = Path(sys.argv[1]).resolve()
    target_path = Path(sys.argv[2]).resolve()
    check_path = Path(sys.argv[3]).resolve()
    forbidden = json.loads(sys.argv[4])

    sys.path.insert(0, str(repo_root))
    from checks._lib.ast_guard import check_forbidden
    from checks._lib.diagnostics import CheckFailure, format_exception

    buf_out = io.StringIO()
    buf_err = io.StringIO()

    # Stage 1: AST static guard
    try:
        source = target_path.read_text(encoding="utf-8")
        check_forbidden(source, forbidden)
    except SyntaxError as exc:
        msg, detail = format_exception(exc, target_path)
        emit({"passed": False, "stage": "syntax", "message": msg, "detail": detail, "stdout": "", "stderr": ""})
        return
    except CheckFailure as exc:
        emit({"passed": False, "stage": "ast_guard", "message": exc.message, "detail": exc.detail, "stdout": "", "stderr": ""})
        return
    except Exception as exc:
        msg, detail = format_exception(exc, target_path)
        emit({"passed": False, "stage": "harness_error", "message": msg, "detail": detail, "stdout": "", "stderr": ""})
        return

    # Stage 2: Layer 1 readable sample tests (`if __name__ == "__main__":`)
    try:
        with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
            runpy.run_path(str(target_path), run_name="__main__")
    except BaseException as exc:
        if isinstance(exc, SystemExit) and exc.code in (None, 0):
            pass
        else:
            msg, detail = format_exception(exc, target_path)
            emit({
                "passed": False,
                "stage": "sample_tests",
                "message": msg,
                "detail": detail,
                "stdout": buf_out.getvalue(),
                "stderr": buf_err.getvalue(),
            })
            return

    # Stage 3: Layer 2 hidden invariant & complexity checks
    try:
        with contextlib.redirect_stdout(buf_out), contextlib.redirect_stderr(buf_err):
            student_mod = load_module("_dsalings_student_mod", target_path)
            check_mod = load_module("_dsalings_check_mod", check_path)
            if not hasattr(check_mod, "verify"):
                raise RuntimeError(f"校验脚本缺少 verify(mod, target_path) 函数：{check_path}")
            check_mod.verify(student_mod, target_path)
    except BaseException as exc:
        msg, detail = format_exception(exc, target_path)
        stage = "invariant_checks"
        if isinstance(exc, RuntimeError) and "校验脚本缺少" in str(exc):
            stage = "harness_error"
        emit({
            "passed": False,
            "stage": stage,
            "message": msg,
            "detail": detail,
            "stdout": buf_out.getvalue(),
            "stderr": buf_err.getvalue(),
        })
        return

    emit({
        "passed": True,
        "stage": "passed",
        "message": "双层校验全部通过。",
        "detail": "",
        "stdout": buf_out.getvalue(),
        "stderr": buf_err.getvalue(),
    })

if __name__ == "__main__":
    main()
"""


@dataclass(frozen=True)
class RunResult:
    exercise_id: str
    passed: bool
    stage: str
    message: str
    detail: str
    stdout: str
    stderr: str
    duration_ms: int


def run_exercise(
    repo_root: Path,
    exercise: Exercise,
    target_override: Path | None = None,
) -> RunResult:
    """Execute one exercise through the isolated two-layer verification harness."""
    root = repo_root.resolve()
    target = (target_override if target_override is not None else root / exercise.path).resolve()
    check_path = (root / exercise.check).resolve()

    if not target.exists():
        return RunResult(
            exercise_id=exercise.id,
            passed=False,
            stage="harness_error",
            message=f"找不到练习文件：{target}",
            detail="请确认仓库目录完整，或使用 `dsalings reset` 恢复。",
            stdout="",
            stderr="",
            duration_ms=0,
        )
    if not check_path.exists():
        return RunResult(
            exercise_id=exercise.id,
            passed=False,
            stage="harness_error",
            message=f"找不到校验脚本：{check_path}",
            detail="请联系课程维护者检查 checks/ 目录。",
            stdout="",
            stderr="",
            duration_ms=0,
        )

    env = os.environ.copy()
    env["PYTHONUTF8"] = "1"
    env["PYTHONDONTWRITEBYTECODE"] = "1"

    cmd = [
        sys.executable,
        "-I",
        "-c",
        _HARNESS_SOURCE,
        str(root),
        str(target),
        str(check_path),
        json.dumps(list(exercise.forbidden_calls), ensure_ascii=False),
    ]

    t0 = time.monotonic()
    try:
        proc = subprocess.run(
            cmd,
            cwd=str(root),
            env=env,
            capture_output=True,
            text=True,
            encoding="utf-8",
            errors="replace",
            timeout=exercise.timeout_sec,
            check=False,
        )
    except subprocess.TimeoutExpired:
        duration_ms = int((time.monotonic() - t0) * 1000)
        return RunResult(
            exercise_id=exercise.id,
            passed=False,
            stage="timeout",
            message=f"运行超时（超过 {exercise.timeout_sec:.1f} 秒）",
            detail=(
                "可能存在死循环或复杂度退化：\n"
                "  · 二分查找：检查区间边界更新是否保证每轮缩小（lo = mid + 1 / hi = mid - 1）。\n"
                "  · 链表操作：检查是否误造自环或忘记推进游标指针。\n"
                "  · 循环/递归：检查终止条件是否覆盖空输入与边界值。"
            ),
            stdout="",
            stderr="",
            duration_ms=duration_ms,
        )

    duration_ms = int((time.monotonic() - t0) * 1000)
    raw_out = proc.stdout or ""
    marker_idx = raw_out.rfind(_RESULT_MARKER)
    if marker_idx == -1:
        detail_parts = []
        if raw_out.strip():
            detail_parts.append(raw_out.strip())
        if proc.stderr and proc.stderr.strip():
            detail_parts.append(proc.stderr.strip())
        return RunResult(
            exercise_id=exercise.id,
            passed=False,
            stage="harness_error",
            message=f"评测子进程异常退出（exit code {proc.returncode}）",
            detail="\n".join(detail_parts)[:1500],
            stdout=raw_out,
            stderr=proc.stderr or "",
            duration_ms=duration_ms,
        )

    json_line = raw_out[marker_idx + len(_RESULT_MARKER) :].splitlines()[0].strip()
    try:
        payload = json.loads(json_line)
    except json.JSONDecodeError as exc:
        return RunResult(
            exercise_id=exercise.id,
            passed=False,
            stage="harness_error",
            message="无法解析评测子进程输出",
            detail=f"{exc}\n原始行：{json_line[:400]}",
            stdout=raw_out,
            stderr=proc.stderr or "",
            duration_ms=duration_ms,
        )

    return RunResult(
        exercise_id=exercise.id,
        passed=bool(payload.get("passed", False)),
        stage=str(payload.get("stage", "harness_error")),
        message=str(payload.get("message", "")),
        detail=str(payload.get("detail", "")),
        stdout=str(payload.get("stdout", "")),
        stderr=str(payload.get("stderr", "")),
        duration_ms=duration_ms,
    )
