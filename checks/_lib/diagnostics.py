"""Student-friendly Chinese diagnostics for Layer 1 & Layer 2 failures."""

from __future__ import annotations

import traceback
from pathlib import Path


class CheckFailure(Exception):
    """Structured pedagogical verification failure."""

    def __init__(self, message: str, detail: str = "") -> None:
        super().__init__(message)
        self.message = message
        self.detail = detail


def _extract_location(exc: BaseException, target_path: Path) -> str:
    tb = exc.__traceback__
    target_str = str(target_path.resolve())
    chosen = None
    while tb is not None:
        fname = str(Path(tb.tb_frame.f_code.co_filename).resolve())
        if fname == target_str:
            chosen = (target_path.name, tb.tb_lineno)
        tb = tb.tb_next
    if chosen is not None:
        return f"位置：{chosen[0]}:{chosen[1]}"
    return ""


def format_exception(exc: BaseException, target_path: Path) -> tuple[str, str]:
    """Convert any exception into a concise `(message, detail)` pair."""
    if isinstance(exc, CheckFailure):
        return exc.message, exc.detail

    if isinstance(exc, SyntaxError):
        loc = f"第 {exc.lineno} 行" if exc.lineno else "未知位置"
        line = (exc.text or "").rstrip("\n")
        detail_lines = [f"文件：{target_path.name}（{loc}）"]
        if line:
            detail_lines.append(line)
            if exc.offset and exc.offset > 0:
                detail_lines.append(" " * (exc.offset - 1) + "^")
        return f"语法错误：{exc.msg}", "\n".join(detail_lines)

    loc = _extract_location(exc, target_path)

    if isinstance(exc, RecursionError):
        detail = (
            "函数递归深度超出 Python 上限。\n"
            "请检查：\n"
            "  1. 是否缺少基准情形（Base Case），或基准情形未被命中（例如负输入）。\n"
            "  2. 递归调用参数是否严格朝基准情形收敛。\n"
            "  3. 对于要求常数栈空间的题目，请改写为迭代循环。"
        )
        if loc:
            detail = f"{loc}\n{detail}"
        return "递归栈溢出（RecursionError）", detail

    if isinstance(exc, NotImplementedError):
        msg = f"存在尚未补全的逻辑：{exc}" if str(exc) else "存在尚未补全的函数或代码分支（NotImplementedError）"
        return msg, loc

    if isinstance(exc, AssertionError):
        msg = str(exc).strip() or "示例断言未通过（AssertionError）"
        tb_tail = "".join(traceback.format_exception(type(exc), exc, exc.__traceback__))
        detail = f"{loc}\n{msg}" if loc and msg not in loc else (loc or "")
        # Include the offending assert source line when helpful
        for line in reversed(tb_tail.splitlines()):
            if "assert " in line:
                snippet = line.strip()
                detail = f"{loc}\n失败断言：{snippet}" if loc else f"失败断言：{snippet}"
                break
        return f"断言失败：{msg}" if str(exc).strip() else "断言失败", detail

    if isinstance(exc, IndexError):
        detail = "下标越界，请检查 0-based 边界（合法范围为 0 <= i < len）以及空数组特判。"
        if loc:
            detail = f"{loc}\n{detail}"
        return f"索引越界（IndexError）：{exc}", detail

    if isinstance(exc, AttributeError):
        detail = "属性访问失败（常见原因：对 None 访问 .next / .val，未做空链表或尾节点判空）。"
        if loc:
            detail = f"{loc}\n{detail}"
        return f"属性错误（AttributeError）：{exc}", detail

    if isinstance(exc, TypeError):
        detail = f"{loc}\n请检查函数参数个数、返回值类型或比较对象是否兼容。" if loc else "请检查函数参数个数、返回值类型或比较对象是否兼容。"
        return f"类型错误（TypeError）：{exc}", detail

    if isinstance(exc, KeyError):
        detail = f"{loc}\n字典键不存在，请确认键是否已初始化或使用 .get() 处理。" if loc else ""
        return f"键不存在（KeyError）：{exc}", detail

    if isinstance(exc, ValueError):
        detail = loc or ""
        return f"数值错误（ValueError）：{exc}", detail

    tb_lines = traceback.format_exception(type(exc), exc, exc.__traceback__)
    return f"{type(exc).__name__}: {exc}", "".join(tb_lines[-6:]).strip()
