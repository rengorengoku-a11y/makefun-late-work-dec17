"""Write a single-line excuse for being late to work.

The competition gate requires UTF-8 text of 1 to 140 characters in
``entry.txt`` inside the output directory named by ``MAKEFUN_OUTPUT_DIR``
(default ``/output``).
"""

import os
from pathlib import Path

# The excuse is a mundane self-own: the narrator caused the lateness and
# denied it in standup before the commute proved otherwise.
LINE = (
    "Sorry I'm late: I joined the 9:00 standup from bed, said 'no blockers,' "
    "then realized getting here was the blocker I had just denied."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, f"line must be 1-140 characters, got {len(LINE)}"
    assert LINE.strip(), "line must not be only whitespace"
    assert "\n" not in LINE, "entry must be a single line"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
