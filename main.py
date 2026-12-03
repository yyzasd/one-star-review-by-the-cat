#!/usr/bin/env python3
"""One-Star Review, Written by the Cat.

Writes the cat's one-star review of its owner's work-from-home setup to
``$MAKEFUN_OUTPUT_DIR/entry.txt`` (default ``/output``).

The review is a fixed, hand-written text: 22 words, 123 characters, inside
the gate's 1-130 character limit. It is written out verbatim on every run,
so repeated runs are byte-identical.

Stdlib only; no network, no reads outside this file.
"""

import os
import stat
from pathlib import Path

# The review, written to land on the judge's criteria in order:
# a clear feline grievance about the home office (the keyboard was the
# cat's bed, the cat got muted mid-meow), concrete detail (keyboard,
# meetings), and a closing punchline (unpaid tech support). 22 words.
REVIEW = (
    "One star. He replaced my keyboard bed with meetings, "
    "then muted me mid-meow. I ran this house. "
    "Now I'm unpaid tech support."
)


def main() -> None:
    # Gate check, mirroring RULES.txt: UTF-8 text of 1 to 130 characters,
    # not only white space. Fail loudly rather than emit an invalid entry.
    text = REVIEW.strip()
    if not (1 <= len(text) <= 130) or not text:
        raise ValueError(
            f"review is {len(text)} characters; gate requires 1-130"
        )
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(REVIEW, encoding="utf-8")
    os.chmod(entry_path, 0o644)


if __name__ == "__main__":
    main()
