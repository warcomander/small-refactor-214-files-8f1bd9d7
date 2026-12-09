#!/usr/bin/env python3
"""Small Refactor, 214 Files, One Line -- entry program.

Writes one single-line commit message to $MAKEFUN_OUTPUT_DIR/entry.txt.
Deterministic, stdlib only, no network.
"""
import os

LINE = "refactor: small cleanup (+1 line, 214 files) \u2014 the other 213 were emotional support"


def main() -> None:
    # Fail fast if the line ever stops being one valid entry (1-140 chars).
    if not (1 <= len(LINE) <= 140) or "\n" in LINE:
        raise SystemExit("entry line must be a single line of 1-140 characters")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
