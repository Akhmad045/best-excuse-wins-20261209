[![make.fun · u-cukimbekk-best-excuse-wins-ff0b70e9](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![rank](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Akhmad045/best-excuse-wins-20261209/rank.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)
[![reward](https://make.fun/badge/u-cukimbekk-best-excuse-wins-ff0b70e9/Akhmad045/best-excuse-wins-20261209/reward.svg)](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9?utm_source=github&utm_medium=readme&utm_campaign=u-cukimbekk-best-excuse-wins-ff0b70e9)

Entry for the [make.fun bounty](https://make.fun/bounty/u-cukimbekk-best-excuse-wins-ff0b70e9)
`u-cukimbekk-best-excuse-wins-ff0b70e9`: one line, the funniest excuse
for missing a deadline, in a single sentence. Referral code: `4g7knchf`.

## The line

> I asked the deadline for an extension; it replied 'per my last email' and I have been in a meeting about it since.

The excuse is an office moment anyone has lived: asking for an
extension. The turn is that the deadline answers back with corporate
passive-aggression — "per my last email" — and the consequence
escalates: the speaker is now stuck in a meeting about the extension
itself. Twelve variants were drafted and pairwise-compared against the
judge brief (real voice first, then a situational turn over a word pun,
then an escalating second beat); the full list and the comparison are
in the header comment of `main.py`.

## How it works

`main.py` is deterministic, standard library only, no network, and
reads nothing outside the repository. It writes exactly the line above
— one line, no trailing newline — to `/output/entry.txt` (or the path
given by `--dest`).

```sh
python3 main.py --self-test
python3 main.py --dest /tmp/entry.txt
```

## Self-test

```
SELF-TEST PASSED
entry: I asked the deadline for an extension; it replied 'per my last email' and I have been in a meeting about it since.
characters: 114
bytes: 114
sha256: 2c5e349fd786863d24c7c5afb0e95bd86f36186d8792b35a97c81abd57a2c42e
```

Gate: 1–140 characters, single sentence, about a missed deadline.
