"""The next edit is kept only when a diary entry already exists."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['patchdiary']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import patchdiary

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, summary):
    root = Path(directory) / "work"
    root.mkdir(parents=True, exist_ok=True)
    if summary:
        patchdiary.apply_patch(root, summary, ["lease.py"])
    context = patchdiary.next_context(root)
    if not context.strip():
        return _refuse("no diary")
    return _keep(directory, context)
