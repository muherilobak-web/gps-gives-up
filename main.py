"""Where the GPS Finally Gives Up.

A tiny, deterministic program that writes the entry line -- the exact
words the GPS says the moment it stops trying -- to entry.txt in the
output directory. No network, no dependencies.
"""

import os
import sys

ENTRY_LINE = (
    "I told you to turn here four times, so from here on "
    "you're on your own — good luck finding your way home."
)


def main() -> int:
    line = ENTRY_LINE

    # Validate the line before anything is written.
    if not line:
        print("error: entry line is empty", file=sys.stderr)
        return 1
    if line != line.strip():
        print("error: entry line has leading or trailing whitespace",
              file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line:
        print("error: entry line must be exactly one line",
              file=sys.stderr)
        return 1
    if len(line) > 200:
        print("error: entry line exceeds 200 characters", file=sys.stderr)
        return 1

    output_dir = os.environ.get("OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
