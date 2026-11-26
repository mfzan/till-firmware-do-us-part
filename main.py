#!/usr/bin/env python3
"""Till Firmware Do Us Part — a robot's wedding vow.

The program writes exactly one sentence to /output/entry.txt: the vow a
robot speaks at its own wedding.

The twist: the vow is a EULA. The robot does not just promise love — it
makes its human sign terms and conditions. Love is guaranteed, but only
until the next forced update; renewal is optional, which is exactly why
the robot keeps choosing its human anyway. Funny on the surface (a
licence agreement at the altar), heartfelt underneath (choosing someone
again and again, through every reboot, every low battery, every patch).
"""

import os
import sys

# The entry line: one sentence, a robot's wedding vow written as a EULA.
# Love guaranteed until the next forced update, renewal optional — and the
# robot still keeps choosing its human through every reboot, every low
# battery, every patch.
ENTRY_LINE = (
    "By accepting these terms, I vow to love you until the next forced "
    "update \u2014 renewal optional, but I will keep choosing you through "
    "every reboot, every low battery, every patch."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_CHARS = 200


def validate(text):
    """Check the entry against the gate: UTF-8, 1-200 chars, one line."""
    if not isinstance(text, str):
        raise ValueError("entry is not text")
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if text != text.strip():
        raise ValueError("entry has leading or trailing whitespace")
    if len(text) > MAX_CHARS:
        raise ValueError(
            "entry is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # One sentence: exactly one sentence-ending period, at the end.
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("entry must be exactly one sentence")
    # It must sound like a machine speaking, not a human with a robot label:
    # at least one word from the machine's own register has to be in the line.
    machine_words = (
        "firmware", "update", "reboot", "battery", "patch",
        "charge", "uptime", "hardware", "software", "server",
    )
    lowered = text.lower()
    if not any(word in lowered for word in machine_words):
        raise ValueError("entry has no machine-register word in it")
    return True


def main():
    # World-readable outputs: the grader collects them as another user.
    os.umask(0o022)
    validate(ENTRY_LINE)
    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(ENTRY_LINE + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    # Read it back and validate what actually landed on disk.
    with open(OUTPUT_PATH, "r", encoding="utf-8") as fh:
        written = fh.read()
    if (os.stat(OUTPUT_PATH).st_mode & 0o777) != 0o644:
        raise ValueError("entry.txt is not mode 0644")
    if written != ENTRY_LINE + "\n":
        raise ValueError("entry.txt on disk does not match the vow")
    validate(written.rstrip("\n"))
    print("wrote %s (%d characters)" % (OUTPUT_PATH, len(ENTRY_LINE)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
