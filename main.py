#!/usr/bin/env python3
"""Print the winning one-word Wi-Fi description.

Entry for make.fun's 'One Word for Your Wi-Fi' bounty.
Writes exactly one word — "Gaslighting" (11 characters, no trailing
newline in the file) — to stdout and to /output/entry.txt for the grader.
No network, no dependencies, no randomness: deterministic,
so every run produces the identical output.
"""

import os

WORD = "Gaslighting"


def main() -> None:
    print(WORD)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(WORD)


if __name__ == "__main__":
    main()
