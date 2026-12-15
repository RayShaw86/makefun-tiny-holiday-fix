#!/usr/bin/env python3
"""Tiny Holiday: print a one-line invented micro-holiday and save it."""

import os

TEXT = (
    "Lint Pocket Day: tuck the day's softest pocket lint into a "
    "thimble jar and toast the tiny winter your coat carried for you."
)


def try_write(path: str) -> None:
    """Write TEXT to path, silently tolerating read-only locations."""
    try:
        directory = os.path.dirname(path)
        if directory:
            os.makedirs(directory, exist_ok=True)
        with open(path, "w", encoding="utf-8") as handle:
            handle.write(TEXT + "\n")
    except OSError:
        pass


def main() -> int:
    print(TEXT)
    # Primary output location for the runner.
    try_write("/output/entry.txt")
    # Local copy so `entry.txt` also exists beside the working directory
    # when it is writable; a read-only cwd must not crash the run.
    try_write(os.path.join(os.getcwd(), "entry.txt"))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
