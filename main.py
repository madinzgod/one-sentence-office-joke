#!/usr/bin/env python3
"""Entry for make.fun's "The One-Sentence Office Joke-Off" bounty.

Writes one original one-sentence office joke to /output/entry.txt
(gate: 1-199 characters, a single sentence).
"""

import os

LINE = (
    "Our status meeting could have been an email, the email could have been a "
    "shrug, and the shrug got promoted to middle management."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
