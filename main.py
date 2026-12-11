"""Write the funniest error message for the make.fun bounty.

Deterministic, standard library only: no network, no files read, no clock.
Writes exactly one sentence of 22 words and 121 characters to
<output>/entry.txt with no trailing newline.
"""

import os
from pathlib import Path

LINE = (
    "ERROR 0x00000409: Your alarm was snoozed 6 times, so the system has "
    "accepted that you are not, in fact, a morning person."
)

# The sealed gate accepts 1 to 180 characters and the task caps the entry
# at one sentence of 25 words or fewer. Fail loudly here rather than
# shipping a line the gate or the judge would refuse.
if not 1 <= len(LINE) <= 180:
    raise ValueError(f"entry line is {len(LINE)} characters, must be 1-180")
if len(LINE.split()) > 25:
    raise ValueError(f"entry line is {len(LINE.split())} words, must be <= 25")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
