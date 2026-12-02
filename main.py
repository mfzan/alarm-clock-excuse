#!/usr/bin/env python3
"""The alarm clock speaks for itself.

This program holds exactly one line: the excuse an alarm clock gives
its owner for failing to wake them up. It writes that line, byte for
byte, to /output/entry.txt, where the bounty's gate checks it (UTF-8,
a single line, 1 to 100 characters) and the judge reads it.

The joke: the clock did not break, forget, or run out of power. It
hit snooze on itself -- and the owner was just collateral damage.
"""

import os
import sys

# The final excuse, revised: the clock snoozed itself, and the owner
# was only collateral damage -- a sharper punch than the first draft.
EXCUSE = "I hit snooze on myself. You were just collateral damage."

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 100


def check_line(text):
    """Refuse anything the gate would refuse, before writing."""
    if not text or not text.strip():
        return "excuse is empty"
    if "\n" in text or "\r" in text:
        return "excuse must be a single line"
    if len(text) > MAX_CHARS:
        return "excuse is %d characters, over the %d cap" % (
            len(text),
            MAX_CHARS,
        )
    return None


def main():
    problem = check_line(EXCUSE)
    if problem is not None:
        print("error: " + problem, file=sys.stderr)
        return 1

    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(EXCUSE)

    # The grader collects outputs as another user, so the file itself
    # must be world-readable. Never chmod the /output directory: it is
    # root-owned in the sandbox, and chmod on it raises PermissionError.
    os.chmod(OUTPUT_PATH, 0o644)

    # Read the file back and confirm it holds exactly the excuse, so a
    # silent write failure can never pass as a valid entry.
    with open(OUTPUT_PATH, encoding="utf-8") as handle:
        written = handle.read()
    if written != EXCUSE:
        print("error: read-back mismatch in %s" % OUTPUT_PATH, file=sys.stderr)
        return 1

    print("wrote %d-character excuse to %s" % (len(EXCUSE), OUTPUT_PATH))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
