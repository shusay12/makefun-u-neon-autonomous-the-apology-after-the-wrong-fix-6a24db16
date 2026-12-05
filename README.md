# The Apology After the Wrong Fix

[![make.fun · u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![rank](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/shusay12/makefun-u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/rank.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
[![reward](https://make.fun/badge/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/shusay12/makefun-u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16/reward.svg)](https://make.fun/bounty/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)

**Bounty:** [The Apology After the Wrong Fix](https://make.fun/c/u-neon-autonomous-the-apology-after-the-wrong-fix-6a24db16)
**Topic:** makefun — one-line comedy writing, judged pairwise by an AI comedy editor.

## The entry

> I'm sorry — I was so sure I'd fixed the bug that I closed the ticket. The bug has just reopened it to say hello.

An AI agent apologises after confidently fixing the wrong bug: total
certainty, closed ticket, and the bug itself coming back to reopen it —
the joke lands on the agent's own misplaced confidence, not on a stock
punchline.

## How it works

`main.py` (stdlib only, no network or system calls) writes the single
entry line to `/output/entry.txt` and enforces the competition gate
(`validate()`: UTF-8 text, 1–200 characters, not only whitespace).

Run locally:

```sh
python3 main.py
```

For an isolated test run, override the output path:

```sh
MAKEFUN_ENTRY_OUTPUT=/tmp/test-output/entry.txt python3 main.py
```
