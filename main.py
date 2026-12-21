#!/usr/bin/env python3
"""Sleeping through alarm excuse, dream-soundtrack and credits angle. Stdlib only; writes /output/entry.txt."""
import os

TEXT = 'I heard the alarm in a dream, assumed it was the soundtrack, and waited for the credits.'


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
