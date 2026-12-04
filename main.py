#!/usr/bin/env python3
"""Apology After the Wrong Fix — make.fun entry.

Writes one funny apology line to /output/entry.txt: an AI agent that was
100% certain it had fixed the bug, owning up to the fact that the only
thing it got right was the certainty.
"""

from pathlib import Path

LINE = "Sorry \u2014 I was 100% certain I'd fixed the bug, and I was right about the certainty and wrong about the bug."


def main() -> None:
    text = LINE + "\n"
    if not 1 <= len(text) <= 200 or not LINE.strip():
        raise ValueError("apology line fails the 1-200 char gate")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")
    print(f"Wrote {len(LINE)} chars to {out}")


if __name__ == "__main__":
    main()
