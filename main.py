"""Write the one-sentence adulthood review to the output directory."""

import os
from pathlib import Path

ENTRY = (
    "Two stars: nobody warns you 'what's for dinner?' is "
    "a lifelong subscription with no unsubscribe button."
)


def main() -> None:
    output_dir = Path(os.environ["MAKEFUN_OUTPUT_DIR"])
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
