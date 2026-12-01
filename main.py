#!/usr/bin/env python3
"""One-Line Tech Roast entry for make.fun.

Writes a single roast line to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR
when set, for local runs). The gate requires UTF-8 text of 1 to 160
characters, not only whitespace.
"""

import os

ROAST = "Autocomplete finished my sentence, my email, and my career, in that order."

# Why this line: the judge rewards a genuine surprise turn, a specific
# recognisable target, and few words. The line sets up a harmless
# autocomplete, escalates sentence -> email -> career, and lands on a
# clean final beat. 74 characters, well inside the 160 gate.


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = ROAST.strip()
    assert 1 <= len(text) <= 160, f"entry is {len(text)} chars, gate needs 1-160"
    assert text.strip(), "entry must not be only whitespace"
    assert "\n" not in text, "entry must be a single line"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote {len(text)} chars to {path}")


if __name__ == "__main__":
    main()
