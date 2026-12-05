#!/usr/bin/env python3
"""Bitcoin price tomorrow: one number, one reason.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
The competition gate is checked before anything is written: the file must
be UTF-8 text of 1-280 characters, not only whitespace, and must carry
exactly one price (one exact number, no range) plus one sentence of
reasoning. If any check fails the program refuses and writes nothing.
"""
import os
import re
import sys

LINE = (
    "$42,850. The -9.5% flush leaves sellers pressing the $43,000 shelf "
    "into the close, with the $40,702 intraday low untested until Asia opens."
)


def main() -> int:
    text = LINE.strip()
    if not text:
        print("refusing: line is empty", file=sys.stderr)
        return 1
    if "\n" in text or "\r" in text:
        print("refusing: entry must be a single block of text", file=sys.stderr)
        return 1
    # The call is one exact price: it leads the entry, and there is no
    # range, band, or second price-as-a-call anywhere in the text
    # ("$X-$Y", "$X or $Y", "$X to $Y"). Dollar figures inside the
    # reasoning are named levels, which the brief asks for, not extra calls.
    if not re.match(r"^\$\d[\d,]*\.", text):
        print("refusing: entry must lead with one exact price", file=sys.stderr)
        return 1
    if re.search(r"\$\d[\d,]*\s*[-–—]\s*\$|\$\d[\d,]*\s+(or|to)\s+\$",
                 text):
        print("refusing: a range or a second price is not a call",
              file=sys.stderr)
        return 1
    # One sentence of reasoning after the price: exactly one sentence.
    # (A decimal point inside a figure, e.g. 9.5%, is not a sentence break.)
    reasoning = text.split(".", 1)[1].strip()
    if ". " in reasoning or not reasoning.endswith("."):
        print("refusing: reasoning must be exactly one sentence",
              file=sys.stderr)
        return 1
    n_chars = len(text)
    if n_chars < 1 or n_chars > 280:
        print(f"refusing: {n_chars} characters, gate is 1-280", file=sys.stderr)
        return 1
    # The gate reads the file, so validate exactly what will be written
    # (text plus its trailing newline), not just the bare text.
    payload = text + "\n"
    if len(payload) < 1 or len(payload) > 280:
        print(f"refusing: file would be {len(payload)} characters, gate is 1-280",
              file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(payload)
    with open(path, encoding="utf-8") as f:
        back = f.read()
    if back != payload:
        print("refusing: read-back mismatch", file=sys.stderr)
        return 1
    print(f"wrote {path}: {n_chars} characters ({len(payload)} with newline)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
