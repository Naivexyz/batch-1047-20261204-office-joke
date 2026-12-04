"""Write one original office-life joke to $MAKEFUN_OUTPUT_DIR/entry.txt.

Standard library only. Deterministic: the same bytes on every run.
"""

import os

JOKE = (
    'Our manager calls the weekly stand-up "a quick sync," which is '
    "corporate for forty-five minutes of watching Dave re-explain the "
    "spreadsheet he built to avoid doing the spreadsheet."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
