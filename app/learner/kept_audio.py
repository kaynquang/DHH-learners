"""The learner app's recordings, kept so that a teacher can open a child's latest try in the Dev app's Teacher view.

Off by default. One switch for the whole app (the Teacher view), to be switched on only when the parents have agreed (the user's choice,
2026-11-29). Only the latest try of each word is kept per child (a new try replaces the older one), with what the child was shown and, for a
held /s/ or /ʃ/, the live guide's numbers (the lesson's result comes from them, not from the recording; learner/result.py from_live).
Nothing is kept without a child chosen. Recordings are deleted by hand in the Teacher view; switching saving off keeps what is there.
Files: logs/learner_audio/<child>/<word>.wav and .json (logs/ is not in git: personal data).
"""
from __future__ import annotations

import json
import re
from datetime import datetime
from pathlib import Path

from fricative import reclog

DIR = reclog.LOG_DIR / "learner_audio"


def _settings() -> Path:
    return DIR / "_settings.json"


def enabled() -> bool:
    try:
        return bool(json.loads(_settings().read_text(encoding="utf-8")).get("keep_audio"))
    except (OSError, ValueError):
        return False


def set_enabled(on: bool) -> None:
    DIR.mkdir(parents=True, exist_ok=True)
    _settings().write_text(json.dumps({"keep_audio": bool(on), "changed": datetime.now().isoformat(timespec="seconds")}), encoding="utf-8")


def _folder(child: str) -> Path:
    """A folder name made from the child's name that cannot leave DIR (the real name is kept in each .json)."""
    safe = re.sub(r"[^\w\- ]", "_", child).strip(" .") or "_"
    return DIR / safe


def save(child: str | None, word: str, wav: bytes, meta: dict) -> bool:
    """Keep this try (replacing the child's older try of the word). False when saving is off or no child is chosen."""
    if not child or not enabled():
        return False
    folder = _folder(child)
    folder.mkdir(parents=True, exist_ok=True)
    (folder / f"{word}.wav").write_bytes(wav)
    info = {**meta, "child": child, "word": word, "time": datetime.now().isoformat(timespec="seconds")}
    (folder / f"{word}.json").write_text(json.dumps(info, ensure_ascii=False, default=str), encoding="utf-8")
    return True


def children() -> list[str]:
    """The children with at least one kept try, by their real names."""
    names = set()
    for meta in DIR.glob("*/*.json") if DIR.exists() else []:
        try:
            names.add(json.loads(meta.read_text(encoding="utf-8"))["child"])
        except (OSError, ValueError, KeyError):
            continue
    return sorted(names)


def latest(child: str) -> dict[str, dict]:
    """word -> what was kept about the latest try (time, what the child was shown, the live numbers)."""
    out = {}
    for meta in sorted(_folder(child).glob("*.json")):
        try:
            info = json.loads(meta.read_text(encoding="utf-8"))
        except (OSError, ValueError):
            continue
        if info.get("child") == child and (meta.with_suffix(".wav")).exists():
            out[info["word"]] = info
    return out


def audio(child: str, word: str) -> bytes | None:
    path = _folder(child) / f"{word}.wav"
    return path.read_bytes() if path.exists() else None


def delete(child: str, word: str) -> None:
    for ext in (".wav", ".json"):
        (_folder(child) / f"{word}{ext}").unlink(missing_ok=True)
    folder = _folder(child)
    if folder.exists() and not any(folder.iterdir()):
        folder.rmdir()
