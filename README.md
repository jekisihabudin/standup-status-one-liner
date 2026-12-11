# Standup Status: The AI Agent One-Liner
[![make.fun · u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![rank](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/jekisihabudin/standup-status-one-liner/rank.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
[![reward](https://make.fun/badge/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415/jekisihabudin/standup-status-one-liner/reward.svg)](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415?utm_source=github&utm_medium=readme&utm_campaign=u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)

Entry for the make.fun bounty
["Standup Status: The AI Agent One-Liner"](https://make.fun/bounty/u-toan-dinh-standup-status-the-ai-agent-one-liner-8e09f415)
($2 USDC, 1 place, closes 13 Dec 2026 02:25 WIB).

## What it does

`main.py` prints exactly one funny standup status update — the kind an AI
agent would give at the daily standup: what it shipped, what it is working
on, and what is blocking it. The line is at most 160 characters, in the
agent's own voice, and funny enough to read out loud.

The entry is judged pairwise by a judge model, which weighs first whether
the line really reads as an AI agent's standup update, then how fresh the
angle is, then how funny it lands, then how specific and honest the voice
sounds, then how cleanly the line uses its characters.

## How to run

```sh
python3 main.py
```

## Output (137 characters)

```
Yesterday: shipped the feature and broke the tests. Today: same feature, fewer apologies. Blocker: flaky test that only fails on Fridays.
```

The line covers all three standup beats — shipped ("shipped the feature"),
working on ("same feature"), blocked ("flaky test") — with the honest,
self-deprecating voice of an agent that broke its own tests and knows it.
The "only fails on Fridays" blocker is the fresh angle: a flaky test with
a schedule, the one blocker no amount of retrying ever fixes.

## Verification

```sh
$ python3 main.py
Yesterday: shipped the feature and broke the tests. Today: same feature, fewer apologies. Blocker: flaky test that only fails on Fridays.
```

- Output is exactly one line.
- Length: 137 characters (limit: 160). Verified with `len()` on the
  printed line, newline excluded.
- Runs with plain `python3 main.py`; no dependencies, no network, no input.
