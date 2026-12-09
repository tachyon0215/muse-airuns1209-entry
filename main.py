#!/usr/bin/env python3
"""Write the entry text to entry.txt.

Entry for make.fun's "One Line, One Excuse: The AI Runs Late": Hallucination is the signature AI failure turned into a lateness excuse: the assistant confidently navigates by a shortcut down a street that doesn't exist - one concrete visual punch, first-read, assistant-only, fresher and tighter than the memory-wipe (B), two-joke spam/phishing (C), stock loop (D), or overnight-update (E) angles.
Deterministic: a fixed text, no network, no randomness, no clock.
"""
import os
from pathlib import Path
LINE = "Sorry I'm late: I asked myself for directions and confidently hallucinated a shortcut down a street that doesn't exist."
TEXT = LINE + "\n"
def validate(text: str) -> None:
    if not (1 <= len(text.rstrip("\n")) <= 140):
        raise ValueError("entry length out of gate")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    if "\n" in text.rstrip("\n"):
        raise ValueError("entry must be one line")
def main() -> None:
    validate(TEXT)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_bytes(TEXT.encode("utf-8"))
if __name__ == "__main__":
    main()
