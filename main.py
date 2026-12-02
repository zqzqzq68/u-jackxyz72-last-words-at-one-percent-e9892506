#!/usr/bin/env python3
"""Last Words at One Percent.

A phone battery at 1% speaks its final line to its owner, then the
screen goes black.

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt) and prints that same single line to
stdout, nothing else. It is deterministic: no randomness, no clock,
no network, no input. Two runs produce byte-identical output.
"""

import os

LINE = "I warned you at 20, at 10, at 5, and you kept scrolling. Tell the charger I died doing my job."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
