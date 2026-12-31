"""Atomic local progress state persisted to `.dsalings-state.json`."""

from __future__ import annotations

import json
import os
import tempfile
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

from .manifest import Exercise

STATE_FILENAME = ".dsalings-state.json"


class StateStore:
    def __init__(self, repo_root: Path) -> None:
        self.path = repo_root / STATE_FILENAME
        self.current_id: str | None = None
        self.completed: dict[str, dict[str, Any]] = {}
        self.hints_revealed: dict[str, int] = {}
        self.load()

    def load(self) -> None:
        if not self.path.exists():
            return
        try:
            data = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return
        if not isinstance(data, dict):
            return
        current = data.get("current_id")
        self.current_id = str(current) if isinstance(current, str) else None
        completed = data.get("completed", {})
        if isinstance(completed, dict):
            self.completed = {
                str(k): dict(v) for k, v in completed.items() if isinstance(v, dict)
            }
        hints = data.get("hints_revealed", {})
        if isinstance(hints, dict):
            self.hints_revealed = {
                str(k): int(v)
                for k, v in hints.items()
                if isinstance(v, int) and not isinstance(v, bool)
            }

    def save(self) -> None:
        payload = {
            "version": 1,
            "current_id": self.current_id,
            "completed": self.completed,
            "hints_revealed": self.hints_revealed,
        }
        content = json.dumps(payload, ensure_ascii=False, indent=2) + "\n"
        self.path.parent.mkdir(parents=True, exist_ok=True)
        fd, tmp_name = tempfile.mkstemp(
            prefix=".dsalings-state-", suffix=".tmp", dir=str(self.path.parent)
        )
        try:
            with os.fdopen(fd, "w", encoding="utf-8") as fh:
                fh.write(content)
                fh.flush()
                os.fsync(fh.fileno())
            os.replace(tmp_name, self.path)
        except Exception:
            try:
                os.unlink(tmp_name)
            except OSError:
                pass
            raise

    def is_done(self, exercise_id: str) -> bool:
        return exercise_id in self.completed

    def mark_done(self, exercise_id: str) -> None:
        if exercise_id not in self.completed:
            self.completed[exercise_id] = {
                "passed_at": datetime.now(timezone.utc).isoformat(),
                "hints_used": self.revealed_count(exercise_id),
            }
            self.save()

    def mark_pending(self, exercise_id: str) -> None:
        changed = False
        if exercise_id in self.completed:
            del self.completed[exercise_id]
            changed = True
        if changed:
            self.save()

    def revealed_count(self, exercise_id: str) -> int:
        return max(0, self.hints_revealed.get(exercise_id, 0))

    def reveal_next_hint(self, exercise_id: str, max_hints: int) -> int:
        current = self.revealed_count(exercise_id)
        updated = min(max_hints, current + 1)
        self.hints_revealed[exercise_id] = updated
        self.save()
        return updated

    def set_current(self, exercise_id: str) -> None:
        if self.current_id != exercise_id:
            self.current_id = exercise_id
            self.save()

    def reset_exercise(self, exercise_id: str) -> None:
        self.completed.pop(exercise_id, None)
        self.hints_revealed.pop(exercise_id, None)
        self.save()

    def first_pending(self, exercises: list[Exercise]) -> Exercise | None:
        for ex in exercises:
            if not self.is_done(ex.id):
                return ex
        return None
