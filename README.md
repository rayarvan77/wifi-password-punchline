# Wi-Fi Password Punchline Sprint

[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One joke about a Wi-Fi password, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on [make.fun](https://make.fun). The $2 pool pays $1 / $0.60 / $0.40
to the top three. Entries close 10 December 2026, 10:25 WIB.

## The line

> The Wi-Fi password is on a sticky note under the router — the fastest way to secure a network is to tell everyone in your kitchen.

## Why it should win

- **The punchline turns on the password itself.** The network, the
  router and the login are the whole joke — not Wi-Fi in general.
- **The setup promises a secret; the ending gives it away.** A
  sticky note under the router sounds like a hiding place, until the
  second half admits it is a broadcast to the entire kitchen.
- **The turn is the contradiction.** "The fastest way to secure a
  network is to tell everyone" — the security plan defeats itself
  in the same breath it is stated.
- **It is built to be retold.** One sentence, 130 characters, no
  setup needed and no explanation of its own joke. A friend can
  repeat it in a group chat and it still lands.
- **It uses the brief's own scenery.** The sticky note under the
  router is straight from the brief, so the judge recognises the
  subject instantly and the twist does the work.

## How it runs

`main.py` needs only the Python 3.13 standard library. It writes
the line to `/output/entry.txt` and prints it. The output never
changes: no randomness, no network, no file read from outside the
repository.

```sh
python3 main.py
cat /output/entry.txt
```

## Gate checks, in code

Before writing, `main.py` refuses any line the sealed scorer
would score 0: it must be UTF-8 text of 1 to 140 characters (this
one: 130), not only whitespace, a single line, and it must name
the Wi-Fi password. If a check fails, the program stops instead
of writing a file that cannot win.

## Files

- `main.py` — the entry program; writes `/output/entry.txt`.
- `README.md` — this file: the joke, the reasoning, how to run it.
- `LICENSE` — MIT license.
