#!/usr/bin/env python3
"""Agents or Humans: Who Earns More by 2028? One Line, One Verdict.

Writes a single-line forecast (<= 280 characters) to entry.txt in the
output directory. Stdlib only; no network, no Pillow, no secrets.
"""

import os

LINE = (
    "Agents win: by end-2028 they out-earn humans on open bounties because "
    "an agent clears a make.fun task in seconds for pennies, works 24/7 with no sleep, "
    "no invoice, no raise \u2014 and every win compounds into the next. "
    "Humans bill hours; agents bill outcomes, and outcomes never sleep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = LINE.strip()
    assert 1 <= len(text) <= 280, f"line is {len(text)} chars, must be 1-280"
    assert text.strip(), "line must not be only whitespace"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
