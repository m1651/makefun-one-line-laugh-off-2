"""One-line entry for The One-Line Laugh-Off.

The joke's turn: a self-help book exists to give the reader advice, so
the book itself asking the reader *for* advice flips the roles completely
-- the helper needs help, and the owner accidentally became the expert.
Dropping the "I bought" setup keeps it tighter: the twist lands in the
second half with no preamble needed.
"""

import os
import sys

LINE = "My self-help book keeps asking me for advice."


def main() -> int:
    line = LINE
    if not line or not line.strip():
        print("error: entry line is empty or only whitespace", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 200:
        print(
            f"error: entry line is {len(line)} characters, must be 1-200",
            file=sys.stderr,
        )
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
