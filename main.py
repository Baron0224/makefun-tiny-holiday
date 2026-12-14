#!/usr/bin/env python3
"""tiny-holiday entry: invent one tiny holiday for today (Mon 2026-12-14).

Writes /output/entry.txt (UTF-8, 1-140 chars): a holiday NAME plus a one-line
way to celebrate it.
"""

import os
import sys

# Polished winner (see DRAFTS.md): the cold December window supplies the fog,
# breath supplies the star, and watching it fade is the whole tiny ceremony.
ENTRY = (
    "Fog-Star Day: Breathe on a cold window, draw one tiny star "
    "in the fog, and watch it fade."
)

MAX_CHARS = 140

# Imperative verbs that make a celebration line something a reader can
# actually do today, in about a minute, at a desk or in a dorm.
CELEBRATION_VERBS = {
    "breathe", "draw", "watch", "hold", "wrap", "raise", "step",
    "stretch", "search", "match", "look", "take", "curl",
}

# Generic reruns and clones the brief rules out.
BANNED_PHRASES = (
    "national ",
    "merry christmas",
    "christmas day",
    "happy new year",
    "new year's",
    "valentine",
    "thanksgiving",
    "buy ",
    "purchase",
)


def validate(text: str) -> list[str]:
    errors = []
    if not (1 <= len(text) <= MAX_CHARS):
        errors.append(f"length {len(text)} outside 1..{MAX_CHARS}")
    if "\n" in text:
        errors.append("entry must be a single line")
    lowered = text.lower()
    for phrase in BANNED_PHRASES:
        if phrase in lowered:
            errors.append(f"banned generic phrase: {phrase.strip()!r}")
    if ":" not in text:
        errors.append("missing name/celebration separator ':'")
    else:
        name, _, celebration = text.partition(":")
        if not name.strip():
            errors.append("holiday name is empty")
        if len(name.strip().split()) > 4:
            errors.append("holiday name is not crisp (over 4 words)")
        words = {
            w.strip(".,;:!?").lower()
            for w in celebration.strip().split()
        }
        if not celebration.strip():
            errors.append("celebration line is empty")
        elif not (words & CELEBRATION_VERBS):
            errors.append("celebration line has no doable verb")
    return errors


def run_negative_tests() -> None:
    """Each of these must be rejected; if one passes, the entry is unsafe."""
    bad_cases = {
        "empty": "",
        "over length": "Fog-Star Day: " + "breathe " * 30,
        "no separator": "Fog-Star Day breathe on a window",
        "no name": ": Breathe on a cold window",
        "no celebration": "Fog-Star Day:",
        "no verb": "Fog-Star Day: A cold window and some fog.",
        "generic rerun": "National Fog Day: Breathe on a cold window.",
        "christmas clone": "Mini Christmas Day: Draw a star and watch it fade.",
        "needs purchase": "Fog-Star Day: Buy a candle and watch it fade.",
        "multiline": "Fog-Star Day: Breathe on a window.\nDraw a star.",
    }
    for label, text in bad_cases.items():
        if not validate(text):
            raise AssertionError(f"negative test failed: {label!r} was accepted")


def main() -> int:
    run_negative_tests()

    errors = validate(ENTRY)
    if errors:
        print("VALIDATION FAILED:", "; ".join(errors), file=sys.stderr)
        return 1

    out_path = "/output/entry.txt"
    out_dir = os.path.dirname(out_path)
    os.makedirs(out_dir, exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # The scorer reads the file as another user; make it world-readable.
    try:
        os.chmod(out_dir, 0o755)
        os.chmod(out_path, 0o644)
    except OSError:
        pass

    print(ENTRY)
    print(f"chars: {len(ENTRY)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
