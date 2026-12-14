"""Write a failed paid wake-up call that escalates into a profitable eyebrow prank.

The $5/$40 contrast supplies the nephew's motive in one reading. The fixed
ASCII line plus one LF occupies 96 bytes, safely inside the character gate.
"""

import os
from pathlib import Path


ENTRY = (
    "I paid my nephew $5 to wake me at 7. "
    "He made $40 letting his friends shave my eyebrows instead."
)


def main() -> None:
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes((ENTRY + "\n").encode("utf-8"))


if __name__ == "__main__":
    main()
