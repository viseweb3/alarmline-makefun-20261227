"""One line said to an alarm clock.

Half-asleep bargaining: five more minutes in exchange for a whole
new personality, with the catch that it all starts tomorrow.
"""

import os
from pathlib import Path

# Finisher check 27 Dec: entry unchanged, gate re-verified before submit.
# 120 characters, inside the 160-character gate from RULES.txt.
ENTRY = (
    "Five more minutes and I'll become a person who exercises, "
    "answers emails, and forgives you—starting tomorrow, obviously."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    assert "\n" not in ENTRY
    assert ENTRY.strip() == ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
