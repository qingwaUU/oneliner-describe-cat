#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes a single line describing one very particular cat to
/output/entry.txt (set MAKEFUN_OUTPUT_DIR to override locally).
Stdlib only, deterministic, no network.
"""

import os

ENTRY = (
    # One line, 129 characters: the whole cat — his looks, his daily
    # crime, and the stare that follows it.
    "A black shadow in white socks who knocks the same plant off the "
    "same shelf every morning at six, then stares at me like I did it."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
