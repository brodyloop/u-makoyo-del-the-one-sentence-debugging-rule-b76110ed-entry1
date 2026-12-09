#!/usr/bin/env python3
"""The One-Sentence Debugging Rule — make.fun entry.

Writes a single debugging rule (one sentence, 1-200 characters) to
/output/entry.txt, validating the gate before writing.
"""

import os
import re
import sys

RULE = (
    "Before you chase the bug, verify the step you assumed succeeded "
    "actually did \u2014 a 200 OK that wrote nothing is the lie that "
    "wastes the day."
)


def is_one_sentence(text: str) -> bool:
    """One sentence: exactly one sentence-terminating mark, at the end."""
    stripped = text.strip()
    if not stripped:
        return False
    # Sentence terminators anywhere except the final character = more
    # than one sentence (abbreviations aside, our rule has none).
    terminators = sum(1 for ch in stripped if ch in ".!?")
    return terminators == 1 and stripped[-1] in ".!?"


def validate(text: str) -> None:
    if not text or not text.strip():
        raise ValueError("entry must not be empty or only whitespace")
    if text != text.strip():
        raise ValueError("entry must not carry leading/trailing whitespace")
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 chars, got {len(text)}")
    if not is_one_sentence(text):
        raise ValueError("entry must be exactly one sentence")
    text.encode("utf-8")  # gate requires UTF-8 text


def main() -> int:
    validate(RULE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RULE)
    print(f"wrote {path} ({len(RULE)} chars, {len(RULE.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
