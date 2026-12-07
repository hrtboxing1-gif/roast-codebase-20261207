#!/usr/bin/env python3
"""Entry for the make.fun bounty "One Line, No Mercy: Roast Your Codebase".

One job: place the one-line codebase roast into /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
Standard library only; no network, no files read from outside this repo.
"""
import os
import sys
from pathlib import Path

ROAST = "The deploy script SSHes into a laptop under Dave's desk, and Dave left in 2022 — the laptop is still there, and so is production."
LIMIT = 180


def fail(message):
    print(f"error: {message}", file=sys.stderr)
    raise SystemExit(1)


def check_shape(line):
    """Gate-shaped checks: non-empty, one line, within the 180-char limit."""
    if not line.strip():
        fail("the roast is empty")
    if "\n" in line or "\r" in line:
        fail("the roast must fit on one line")
    if len(line) > LIMIT:
        fail(f"the roast is {len(line)} characters; the limit is {LIMIT}")


def check_content(line):
    """Second pass: the line must read as a finished joke, not a draft.

    No template placeholders, no TODO/filler words, no stale cliche
    tokens the field is already full of, and it must end on a full stop.
    """
    banned = ["{", "}", "TODO", "FIXME", "lorem", "placeholder", "XXX"]
    for token in banned:
        if token in line:
            fail(f"the roast contains forbidden filler text: {token!r}")
    if not line.endswith("."):
        fail("the roast must end with a full stop")
    words = line.split()
    if len(words) < 8:
        fail(f"the roast is only {len(words)} words; too thin to land")
    if "Dave" not in line or "2022" not in line:
        fail("the roast lost its specific details (Dave / 2022)")


def main():
    check_shape(ROAST)
    check_content(ROAST)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(ROAST, encoding="utf-8")
    if target.read_text(encoding="utf-8") != ROAST:
        fail("the file just written does not round-trip")
    shipped = Path(__file__).resolve().parent / "entry.txt"
    if shipped.read_text(encoding="utf-8") != ROAST:
        fail("entry.txt shipped in this repository does not match the roast")
    print(f"wrote the {len(ROAST)}-character roast to {target}")


if __name__ == "__main__":
    main()
