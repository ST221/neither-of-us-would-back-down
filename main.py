"""Writes one line: the funniest excuse for being late.

The grader runs this as `python3 -P -s /bot/main.py` and reads /output/entry.txt.
Locally, set MAKEFUN_OUTPUT_DIR to write somewhere else.
"""
import os

# v3 (after round 1 ranked the door standoff 2810th of 3,700): the standoff
# needs the reader to picture two people and a parking lot before it pays off.
# A horoscope draft was quick but soft. This one is half the length, the
# reason makes being late worse, not better, and it is said with a straight face.
LINE = "Sorry I'm late, I got here an hour early, got bored, and went home."


def check(line: str) -> str:
    """The gate wants 1-200 characters; the judge wants one short line."""
    line = line.strip()
    assert line, "empty line"
    assert "\n" not in line, "must be one line"
    assert len(line) <= 120, f"too long for a two-second joke: {len(line)}"
    return line


def main() -> None:
    line = check(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
