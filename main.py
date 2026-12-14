"""Writes one line: the funniest excuse for being late.

The grader runs this as `python3 -P -s /bot/main.py` and reads /output/entry.txt.
Locally, set MAKEFUN_OUTPUT_DIR to write somewhere else.
"""
import os

# v4 (round 2 ranked "an hour early, got bored, went home" 1305th of 4,099):
# short and clean, but it is an old joke, so it loses on "surprising".
# Drafts judged pairwise against it: a goose blocking the car (geese jokes are
# everywhere and "negotiate" blurred the punchline), a toddler picking the
# outfit (soft), and this one, which wins on specific + absurd + deadpan:
# the speaker treats a stranger's cat as a matter of jurisdiction.
LINE = "Sorry I'm late, my neighbor's cat fell asleep on my car keys and it's not my cat, so I didn't feel I had the authority."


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
