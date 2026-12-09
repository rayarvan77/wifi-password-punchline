"""Wi-Fi Password Punchline Sprint entry.

One fixed joke about a Wi-Fi password, written to /output/entry.txt.
Python 3.13 standard library only. No randomness, no network, no
reads outside this file: every run prints and writes the same line.
"""

import os
import sys

# Setup: the password is written down in the most obvious spot in
# the house, on a sticky note under the router. Snap: the note
# right next to it says "never share the password" — the rule and
# its violation sit side by side, and the password is the thing
# being shared. The joke is the household's security policy
# arguing with itself in one glance.
# Verified length: 117 characters, inside the gate's 1-140.
JOKE = (
    "The Wi-Fi password is on a sticky note under the router, "
    "right next to the note that says 'never share the password.'"
)

LOWER = 1
UPPER = 140


def check(text):
    """Refuse to write a line the sealed gate would score 0."""
    if not (LOWER <= len(text) <= UPPER):
        raise SystemExit(
            "joke is %d chars, gate needs %d-%d" % (len(text), LOWER, UPPER)
        )
    if not text.strip():
        raise SystemExit("joke must not be only whitespace")
    if "\n" in text or "\r" in text:
        raise SystemExit("joke must be a single line")
    if "Wi-Fi" not in text or "password" not in text:
        raise SystemExit("joke must turn on the Wi-Fi password itself")


def main():
    line = JOKE.strip()
    check(line)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(line + "\n")
    sys.stdout.write(line + "\n")


if __name__ == "__main__":
    main()
