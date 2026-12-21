#!/usr/bin/env python3
"""Dream-soundtrack excuse for sleeping through an alarm (stdlib only)."""
from os import environ
from pathlib import Path

EXCUSE = (
    "I heard the alarm in a dream, assumed it was the soundtrack, "
    "and waited for the credits."
)


def emit() -> Path:
    assert len(EXCUSE) <= 140, "excuse exceeds the 140-character limit"
    destination = Path(environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    destination.mkdir(parents=True, exist_ok=True)
    target = destination / "entry.txt"
    target.write_text(EXCUSE, encoding="utf-8")
    return target


if __name__ == "__main__":
    emit()
