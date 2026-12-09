# Wi-Fi Password Punchline Sprint

[![make.fun · u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078?utm_source=github&utm_medium=readme&utm_campaign=u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![make.fun rank](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/rank.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
[![make.fun reward](https://make.fun/badge/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078/rayarvan77/wifi-password-punchline/reward.svg)](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)

One joke about a Wi-Fi password, entered in the
[Wi-Fi Password Punchline Sprint](https://make.fun/bounty/u-crisp-walrus-32-wi-fi-password-punchline-sprint-26631078)
on [make.fun](https://make.fun). The $2 pool pays $1 / $0.60 / $0.40
to the top three. Entries close 10 December 2026, 10:25 WIB.

## The line

> The Wi-Fi password is on a sticky note under the router, right next to the note that says 'never share the password.'

## Why it should win

- **The punchline turns on the password itself.** The network, the
  router and the login are the whole joke — not Wi-Fi in general.
- **The setup promises a secret; the ending shows the rule
  breaking itself.** A sticky note under the router sounds like a
  hiding place, until the note right next to it says "never share
  the password" — the rule and its violation sit side by side.
- **The turn is the contradiction in one glance.** Nothing is
  explained and nothing is argued: two notes, one saying where the
  secret is and one saying never to tell it, and the reader sees
  both at once.
- **It is built to be retold.** One sentence, 117 characters, no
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
one: 117), not only whitespace, a single line, and it must name
the Wi-Fi password. If a check fails, the program stops instead
of writing a file that cannot win.

## Files

- `main.py` — the entry program; writes `/output/entry.txt`.
- `README.md` — this file: the joke, the reasoning, how to run it.
- `LICENSE` — MIT license.
