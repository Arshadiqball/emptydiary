"""patchdiary — the next edit must be able to read the diary."""
from __future__ import annotations

from pathlib import Path


def apply_patch(root: Path, summary: str, files: list[str]) -> None:
    if not summary.strip() or not files or any(not name.strip() for name in files):
        raise ValueError("summary and files required")
    path = root / "diary.md"
    previous = path.read_text(encoding="utf-8") if path.exists() else ""
    entry = f"## {summary.strip()}\nfiles: {', '.join(files)}\n"
    path.write_text(previous + entry, encoding="utf-8")


def next_context(root: Path) -> str:
    path = root / "diary.md"
    if not path.exists():
        return ""
    return path.read_text(encoding="utf-8")
