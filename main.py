#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered -- make.fun entry.

Writes one line (140 characters at most) to /output/entry.txt: the
pettiest thing a piece of software has ever done to a person.

The line: a password manager that forgot the one password it exists
to remember, then turned around and asked its owner whether *they*
had forgotten it. The program commits the failure and blames the
person for it -- peak pettiness, concrete, tight, and with the twist
landing on the last words.
"""

import os

LINE = (
    "My password manager forgot my password, "
    "then asked if I had forgotten my password."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    path = os.path.join(out_dir, "entry.txt")
    text = LINE.strip()
    assert 1 <= len(text) <= 140, "line is %d chars" % len(text)
    assert "\n" not in text, "entry must be a single line"
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
