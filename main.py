"""Writes one line: the funniest excuse for being late.

The grader runs this as `python3 -P -s /bot/main.py` and reads /output/entry.txt.
Locally, set MAKEFUN_OUTPUT_DIR to write somewhere else.
"""
import os

# v2: the GPS line was a familiar joke with a soft ending. This one is a
# concrete, everyday moment pushed to an absurd standoff, said with a straight face.
LINE = "Sorry I'm late, I held the door for someone still in the parking lot and neither of us would back down."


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
