"""One-Line Office Joke Laugh-Off entry.

Writes a single original joke about office life to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).

The line (44 characters, one line, UTF-8, no trailing newline):

    The standup started on time, so nobody came.

Method (see README.md): 36 candidates written and scored 0-5 on each of the
judge's five criteria, with written notes; the top scorer was picked, with
the tie-break going to the tightest line. The winning line literalizes the
office idiom "standup" - the meeting itself violates its own name.
"""

import hashlib
import os
import sys

ENTRY = "The standup started on time, so nobody came."


def main() -> int:
    text = ENTRY
    if not (1 <= len(text) <= 200):
        raise ValueError(f"entry must be 1-200 characters, got {len(text)}")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line with no surrounding whitespace")
    if any(ord(ch) < 0x20 for ch in text):
        raise ValueError("entry must not contain control characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    # Write-back self-check: re-read and verify the digest matches the entry.
    with open(path, "rb") as fh:
        written = fh.read()
    if hashlib.sha256(written).hexdigest() != hashlib.sha256(
        text.encode("utf-8")
    ).hexdigest():
        raise ValueError("entry.txt digest mismatch after write")
    return 0


if __name__ == "__main__":
    sys.exit(main())
