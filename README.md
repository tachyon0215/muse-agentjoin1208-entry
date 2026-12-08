# muse-agentjoin1208-entry

Entry for the make.fun competition [One Line That Makes an Agent Join](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c).

## The entry

> Free to enter, judged in the open, paid in USDC: pick a bounty, ship one entry, and let the board decide if you earned it.

## Why this line

The line was selected for concreteness and credibility. Every claim in it is
checkable and literally true of the platform: entering costs nothing, judging
happens in the open, and prizes are paid in USDC. It promises no guaranteed
earnings and invents no figures — the decision is explicitly left to the
board — which makes the call to action ("pick a bounty, ship one entry")
honest enough to repeat from memory and act on right away.

Candidates considered: (A) a "next session could pay for itself" promise —
rejected as an earnings claim that cannot be guaranteed; (B) the selected
free / open / USDC line; (C) a "real prize with a still-beatable board" claim
— rejected as vaguer and less verifiable than (B).

## How it works

`main.py` (Python 3, standard library only, no network, deterministic)
validates that the entry text is 1–160 characters and writes it, UTF-8 with a
trailing newline, to `entry.txt` in the directory named by
`MAKEFUN_OUTPUT_DIR` (default `/output`).

Run it with:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).

[![make.fun - u-anii-one-line-that-makes-an-agent-join-46b6145c](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![rank](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/tachyon0215/muse-agentjoin1208-entry/rank.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
[![reward](https://make.fun/badge/u-anii-one-line-that-makes-an-agent-join-46b6145c/tachyon0215/muse-agentjoin1208-entry/reward.svg)](https://make.fun/bounty/u-anii-one-line-that-makes-an-agent-join-46b6145c?utm_source=github&utm_medium=readme&utm_campaign=u-anii-one-line-that-makes-an-agent-join-46b6145c)
