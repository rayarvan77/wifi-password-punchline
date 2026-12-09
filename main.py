"""Wi-Fi Password Punchline Sprint — one-line joke entry.

The program writes exactly one joke to /output/entry.txt and prints
it, so the sealed scorer sees a single UTF-8 line of 1-140 chars.
Only the Python standard library is used, and the output is fixed:
the same joke comes out on every run, with no randomness, no file
reads outside this script, and no network use.
"""

from pathlib import Path

# The joke, in full. Setup: a password hidden in the most obvious
# place in the house. Turn: the hiding spot is so obvious that the
# people it was hidden from — burglars, guests, and the owner — are
# exactly the people who look there first, in that order.
JOKE = (
    "I hid our Wi-Fi password under the router \u2014 the one place "
    "burglars, guests, and I will all look first, in that order."
)

# The sealed gate: 1 to 140 characters, UTF-8, not only whitespace,
# and a single line (no newline inside the joke itself).
MIN_CHARS = 1
MAX_CHARS = 140


def main() -> None:
    text = JOKE.strip()
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"joke is {len(text)} chars, gate needs {MIN_CHARS}-{MAX_CHARS}"
    )
    assert text.strip(), "joke must not be only whitespace"
    assert "\n" not in text, "joke must be a single line"
    assert "Wi-Fi" in text and "password" in text, (
        "joke must turn on the Wi-Fi password itself"
    )

    out_path = Path("/output/entry.txt")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    # One trailing newline only: the file holds the joke plus its
    # line ending, and nothing else for the scorer to trip over.
    out_path.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
