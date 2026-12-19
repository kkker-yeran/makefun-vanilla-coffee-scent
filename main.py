#!/usr/bin/env python3
"""Vanilla-coffee room scent recipe (kitchen ingredients only).

Writes the entry (under about 900 characters) to
/output/entry.txt by default, or to a path given with --output.
"""

import argparse
import os
import stat
import sys
from pathlib import Path

TITLE = "Luxury Vanilla-Coffee Room Scent (simmer pot)"

# Ordinary kitchen ingredients only, with exact quantities.
INGREDIENTS = [
    "500 ml (2 cups) water",
    "3 Tbsp coffee beans, lightly cracked, or 2 Tbsp ground coffee",
    "1 vanilla pod, split, or 1 tsp vanilla extract",
    "1 cinnamon stick; 2 wide strips orange peel, pith scraped off",
    "1 tsp brown sugar; a pinch (1/8 tsp) of fine salt",
]

STEPS = [
    "Put everything in a small saucepan; hold back vanilla extract, "
    "if using, until step 3.",
    "Bring just to a boil, then drop to the lowest simmer -- never "
    "a hard boil.",
    "Simmer uncovered 20-30 minutes, never leaving the pan "
    "unattended; top up with hot water if below half. Stir in "
    "extract off the heat.",
    "Leave pan where steam can drift, or strain into a heatproof "
    "bowl. Re-simmer next day with fresh water.",
]

SCENT = (
    "The scent: warm roasted coffee first, then soft vanilla and "
    "cinnamon with a bright curl of orange, like a quiet cafe at "
    "dawn. Room scent only; do not apply to skin."
)

MAX_CHARS = 900
DEFAULT_OUTPUT = "/output/entry.txt"

# Nothing flammable, nothing for skin: a water-based simmer pot only.
BANNED = ("alcohol", "vodka", "ethanol", "rubbing", "skin oil", "apply to")


def build_entry() -> str:
    lines = [TITLE, "", "You need:"]
    lines += [f"- {item}" for item in INGREDIENTS]
    lines += ["", "Method:"]
    lines += [f"{i}. {step}" for i, step in enumerate(STEPS, 1)]
    lines += ["", SCENT]
    return "\n".join(lines)


def validate(entry: str) -> None:
    if not entry or entry != entry.strip():
        raise ValueError("entry must be non-empty with no outer whitespace")
    if not entry.isascii():
        raise ValueError("entry must be plain ASCII for safe judging")
    if "  " in entry or "\t" in entry or "\r" in entry:
        raise ValueError("entry must not contain double spaces or tabs")
    for cue in ("You need:", "Method:", "The scent:", "Room scent only"):
        if cue not in entry:
            raise ValueError(f"entry must keep the {cue!r} cue")
    lowered = entry.lower()
    for word in BANNED:
        # "do not apply to skin" is the safety note, not an instruction.
        if word in lowered.replace("do not apply to skin", ""):
            raise ValueError(f"entry must not mention {word!r}")
    if len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry is {len(entry)} characters; maximum is {MAX_CHARS}"
        )


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(
        description="Write the vanilla-coffee room scent recipe."
    )
    parser.add_argument(
        "--output",
        default=DEFAULT_OUTPUT,
        help=f"output file path (default: {DEFAULT_OUTPUT})",
    )
    args = parser.parse_args(argv)

    entry = build_entry()
    try:
        validate(entry)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1

    output = Path(args.output)
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(entry + "\n", encoding="utf-8")
    os.chmod(output, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    print(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
