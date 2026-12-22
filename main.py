"""The Mug That Came Back Every Christmas.

One short gift tag, in the tag's own To/From voice.

Candidate tags considered and discarded before settling on the final:

- A tag from a goldfish to its owner ("the bowl is a rental") -- cute,
  but the voice reads as a greeting card, not a label tied to a gift.
- A tag apologising for re-gifting a fruitcake -- the joke is spent in
  the first clause; nothing escalates after it.
- A tag for a houseplant that keeps being returned to the same porch --
  the yearly loop works, but the plant never recognises the trick, so
  the last clause has nobody caught in the act.

The mug wins because every element does work: the canonical To/From
opening, named people, a year that grounds the history, a yearly
re-wrapping that escalates it, and a final clause that is the action
still happening now -- he just thanked her for it again.
"""

import os
from pathlib import Path

CAP = 200  # gate: one short gift tag, at most this many characters

# Final tag. Kept as two joined fragments so the 200-character cap and
# the mid-tag turn (history, then the present-tense punch) stay visible.
TAG_HISTORY = (
    "To: Mark, From: Lisa -- this is the mug you left at my place in 2019; "
)
TAG_PUNCH = "I have wrapped it back every Christmas since, and you just thanked me again."
LINE = TAG_HISTORY + TAG_PUNCH


def check_gate(line: str) -> None:
    """Fail loudly if the tag ever drifts outside the gate."""
    assert 1 <= len(line) <= CAP, f"tag is {len(line)} chars, cap is {CAP}"
    assert "\n" not in line, "tag must be a single line"
    assert line.isascii(), "tag must be plain ASCII"
    assert line == line.strip(), "no leading/trailing whitespace on a tag"


def main():
    check_gate(LINE)
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
