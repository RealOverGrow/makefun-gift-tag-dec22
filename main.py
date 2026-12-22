# The Mug That Came Back Every Christmas
# Gift-tag entry: canonical To/From tag voice, named people and year,
# escalation across Christmases, last clause is the action still happening.
import os

LINE = (
    "To: Mark, From: Lisa -- this is the mug you left at my place in 2019; "
    "I have wrapped it back every Christmas since, and you just thanked me again."
)


def main():
    # Gate: ONE short tag, single line, ASCII, 1-200 characters.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.isascii()
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="ascii") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
