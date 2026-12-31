"""Cross-platform terminal helpers (UTF-8, ANSI colors, non-blocking keys)."""

from __future__ import annotations

import os
import sys
import time

_ANSI_ENABLED = False


def configure_utf8() -> None:
    """Force UTF-8 stdout/stderr encoding on Windows consoles when supported."""
    for stream in (sys.stdout, sys.stderr):
        reconfigure = getattr(stream, "reconfigure", None)
        if callable(reconfigure):
            try:
                reconfigure(encoding="utf-8", errors="replace")
            except (OSError, ValueError):
                pass


def enable_ansi_windows() -> bool:
    """Enable VT100 escape processing on Windows 10+ terminals."""
    if os.name != "nt":
        return True
    try:
        import ctypes

        kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
        handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
        if handle in (0, -1):
            return False
        mode = ctypes.c_uint32()
        if not kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
            return False
        enable_vt = 0x0004  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        return bool(kernel32.SetConsoleMode(handle, mode.value | enable_vt))
    except Exception:
        return False


def init_terminal() -> None:
    """Initialize UTF-8 streams and ANSI color support."""
    global _ANSI_ENABLED
    configure_utf8()
    if os.environ.get("NO_COLOR"):
        _ANSI_ENABLED = False
        return
    if not sys.stdout.isatty():
        _ANSI_ENABLED = False
        return
    if os.name == "nt":
        _ANSI_ENABLED = enable_ansi_windows()
    else:
        _ANSI_ENABLED = True


def _wrap(code: str, text: str) -> str:
    if not _ANSI_ENABLED:
        return text
    return f"\033[{code}m{text}\033[0m"


def green(text: str) -> str:
    return _wrap("32", text)


def red(text: str) -> str:
    return _wrap("31", text)


def yellow(text: str) -> str:
    return _wrap("33", text)


def cyan(text: str) -> str:
    return _wrap("36", text)


def blue(text: str) -> str:
    return _wrap("34", text)


def bold(text: str) -> str:
    return _wrap("1", text)


def dim(text: str) -> str:
    return _wrap("2", text)


def clear_screen() -> None:
    """Clear terminal screen if running interactively."""
    if _ANSI_ENABLED:
        sys.stdout.write("\033[2J\033[H")
        sys.stdout.flush()


def render_progress_bar(done: int, total: int, width: int = 28) -> str:
    """Render an ASCII/Unicode progress bar."""
    if total <= 0:
        return "[" + "·" * width + "] 0/0"
    ratio = max(0.0, min(1.0, done / total))
    filled = int(round(ratio * width))
    bar = green("█" * filled) + dim("░" * (width - filled))
    pct = int(round(ratio * 100))
    return f"[{bar}] {done}/{total} ({pct}%)"


def read_key_nonblocking(timeout_sec: float) -> str | None:
    """Read a single keypress without waiting for Enter, or None on timeout.

    Returns lowercase single characters for standard ASCII keys, or None if
    stdin is not a TTY.
    """
    if not sys.stdin.isatty():
        time.sleep(timeout_sec)
        return None

    if os.name == "nt":
        import msvcrt

        deadline = time.monotonic() + max(0.0, timeout_sec)
        while True:
            if msvcrt.kbhit():  # type: ignore[attr-defined]
                ch = msvcrt.getwch()  # type: ignore[attr-defined]
                if ch in ("\x00", "\xe0"):
                    # Swallow extended key prefix
                    if msvcrt.kbhit():  # type: ignore[attr-defined]
                        msvcrt.getwch()  # type: ignore[attr-defined]
                    return None
                if ch == "\x03":
                    raise KeyboardInterrupt
                return ch.lower()
            if time.monotonic() >= deadline:
                return None
            time.sleep(0.02)
    else:
        import select
        import termios
        import tty

        fd = sys.stdin.fileno()
        old_settings = termios.tcgetattr(fd)
        try:
            tty.setcbreak(fd)
            ready, _, _ = select.select([fd], [], [], max(0.0, timeout_sec))
            if not ready:
                return None
            ch = os.read(fd, 1).decode("utf-8", errors="ignore")
            if ch == "\x03":
                raise KeyboardInterrupt
            if ch == "\x1b":
                # Ignore escape sequences (arrow keys, etc.)
                while select.select([fd], [], [], 0.01)[0]:
                    os.read(fd, 1)
                return None
            return ch.lower() if ch else None
        finally:
            termios.tcsetattr(fd, termios.TCSADRAIN, old_settings)
