"""Bitcoin price forecast for the close of Sunday 6 December 2026.

Writes the entry text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR /
$OUTPUT_DIR when set). Stdlib only; no network, no randomness.
"""

import os

ENTRY = (
    "Bitcoin closes Sunday 6 December 2026 at $56,000. "
    "Thursday's quantum-panic flush from $60,177 to $50,730, "
    "lowest since August 2024, bounced and reclaimed the "
    "$52,884 realised price: a snap-back through the $55,500 "
    "floor-turned-resistance. Wrong if $50,730 breaks; then $48,000."
)


def main():
    out_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {path} ({len(ENTRY)} chars)")


if __name__ == "__main__":
    main()
