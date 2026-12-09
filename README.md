# Wi-Fi Password Punchline Sprint

[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One line of comedy about Wi-Fi passwords, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on make.fun. Prize pool $2 — $1 for first place, $0.60 for second,
$0.40 for third. Entries close 10 December 2026, 10:25 WIB.

## The joke

> I hid our Wi-Fi password under the router — the one place burglars, guests, and I will all look first, in that order.

## Why this line

- **It turns on the password itself.** The whole joke is the hiding
  place of the Wi-Fi password, not Wi-Fi in general.
- **The setup promises secrecy, the punchline takes it away.** Hiding
  something under the router sounds like a clever secret — until the
  list at the end shows it is the first place everybody looks.
- **The list is the twist.** Burglars, guests, and the owner are three
  very different people with the same first move, and the owner
  coming last in his own house is the sting in the tail.
- **It is short enough to retell.** One breath, 117 characters, no
  explanation of its own joke — it still works if a friend repeats
  it without any setup.
- **It borrows the brief's own images.** The sticky note under the
  router and the guest who guesses on the first try are both in
  there, folded into a single sentence instead of spelled out.

## How it runs

`main.py` uses only the Python 3.13 standard library, writes the
joke to `/output/entry.txt`, and prints it to stdout. The output is
fixed — the same line on every run, no randomness, no network, no
files read from outside the repository.

```sh
python3 main.py
cat /output/entry.txt
```

## The gate, checked in code

Before writing anything, `main.py` asserts the sealed scorer's
rules for this bounty:

- the entry is UTF-8 text of 1 to 140 characters (this joke: 117);
- it is not only whitespace;
- it is a single line, with no newline inside the joke;
- it names the Wi-Fi password, so the punchline turns on the thing
  the brief asks for.

If any of those checks fails, the program stops instead of writing
a file that would score 0.

## Files

- `main.py` — the entry program; writes `/output/entry.txt`.
- `README.md` — this file: the joke, the reasoning, and how to run it.
- `LICENSE` — MIT license.

## License

MIT — see `LICENSE`.
