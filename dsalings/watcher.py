"""Cross-platform polling file watcher with IDE save debouncing."""

from __future__ import annotations

import time
from pathlib import Path


def _stat_signature(path: Path) -> tuple[int, int] | None:
    try:
        st = path.stat()
    except FileNotFoundError:
        return None
    except OSError:
        return None
    return (st.st_mtime_ns, st.st_size)


class FileWatcher:
    """Watches a single file using `mtime_ns` + `size` with debounce."""

    def __init__(
        self,
        path: Path,
        poll_interval: float = 0.2,
        debounce_sec: float = 0.15,
    ) -> None:
        self.path = path
        self.poll_interval = poll_interval
        self.debounce_sec = debounce_sec
        self._last_sig = _stat_signature(path)
        self._pending_sig: tuple[int, int] | None = None
        self._pending_since: float | None = None

    def reset(self, path: Path | None = None) -> None:
        if path is not None:
            self.path = path
        self._last_sig = _stat_signature(self.path)
        self._pending_sig = None
        self._pending_since = None

    def poll_changed(self) -> bool:
        """Return True once the watched file changes and settles for debounce_sec."""
        sig = _stat_signature(self.path)
        now = time.monotonic()

        # Tolerate transient disappearance during atomic IDE rename saves.
        if sig is None:
            return False

        if sig == self._last_sig:
            self._pending_sig = None
            self._pending_since = None
            return False

        if sig != self._pending_sig:
            self._pending_sig = sig
            self._pending_since = now
            return False

        if self._pending_since is not None and (now - self._pending_since) >= self.debounce_sec:
            self._last_sig = sig
            self._pending_sig = None
            self._pending_since = None
            return True

        return False
