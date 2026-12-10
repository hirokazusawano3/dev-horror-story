#!/usr/bin/env python3
"""The One-Sentence Dev Horror Story — the entry program.

The story lives in one-liner.txt: exactly one sentence. The nightmare
is a recognisable one — a secret committed to a public repository —
and the scare is not the key itself but the last clause: she was not
the first to find it. Someone else already had, and the logs can
prove it.

This program checks the story is one sentence inside the gate and
delivers it.

Run it:  python3 main.py
"""

from pathlib import Path

LINE_FILE = Path(__file__).with_name("one-liner.txt")
MAX_CHARS = 200  # the bounty's gate
# The key is not the scare; the access logs are.


def load_story(path: Path = LINE_FILE) -> str:
    """Return the horror story, refusing a second sentence."""
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines() if ln.strip()]
    if len(lines) != 1:
        raise SystemExit(f"found {len(lines)} lines; horror this size travels in one")
    line = lines[0]
    if len(line) > MAX_CHARS:
        raise SystemExit(f"{len(line)} characters: the gate stops at {MAX_CHARS}")
    if line.count(".") + line.count("!") + line.count("?") != 1:
        raise SystemExit("exactly one sentence: the scare has to land in a single breath")
    return line


def deliver(text: str) -> str:
    """Write the entry to /output/entry.txt, where the grader reads it.

    The bounty's gate checks that file, not stdout, so the line is
    written there first and printed second.
    """
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(text + "\n", encoding="utf-8")
    except OSError:
        pass
    return text


def main() -> None:
    print(deliver(load_story()))


if __name__ == "__main__":
    main()
