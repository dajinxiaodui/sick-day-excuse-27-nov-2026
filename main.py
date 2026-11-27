"""Entry for the make.fun bounty u-zeroxfive-the-funniest-sick-day-excuse-37423a36.

Writes a single original line to /output/entry.txt (or to
$MAKEFUN_OUTPUT_DIR/entry.txt when that variable is set), deterministically,
with no network access and no randomness.

Second pass: the entry line is checked against the kit's 280-character
gate at import time, so a future edit that grows the line fails loudly.
"""

import os

# Creative choice: the excuse blames a smart appliance, not the person --
# a fridge negotiation at 6 a.m. is absurd yet oddly plausible, which is
# what makes it funny instead of just "I overslept".
LINE = "Sorry, can't come in — my smart fridge locked me out of the kitchen and I've been negotiating with it since 6 a.m."
assert len(LINE) <= 280, f"one-line entry exceeds the 280-character gate ({len(LINE)} chars)"

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)
    print(f"characters: {len(LINE)}")

if __name__ == "__main__":
    main()
