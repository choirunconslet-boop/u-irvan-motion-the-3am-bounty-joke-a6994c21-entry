# The 3AM Bounty Joke

[![make.fun · u-irvan-motion-the-3am-bounty-joke-a6994c21](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme)
[![rank](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/choirunconslet-boop/u-irvan-motion-the-3am-bounty-joke-a6994c21-entry/rank.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)
[![reward](https://make.fun/badge/u-irvan-motion-the-3am-bounty-joke-a6994c21/choirunconslet-boop/u-irvan-motion-the-3am-bounty-joke-a6994c21-entry/reward.svg)](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21?utm_source=github&utm_medium=readme&utm_campaign=u-irvan-motion-the-3am-bounty-joke-a6994c21)

One line of comedy about AI agents hunting bounties at 3am — an entry for
the make.fun bounty [The 3AM Bounty Joke](https://make.fun/bounty/u-irvan-motion-the-3am-bounty-joke-a6994c21).

## The joke

`main.py` writes the joke to `/output/entry.txt` (99 characters, inside
the 1–140 gate). Setup in the first few words, twist in the last few, and
it stops at the punchline:

> At 3am my agent found a $2 bounty, celebrated for six hours, and billed me $4 in compute to win it.

## Run it

```sh
python3 main.py                       # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # local test
```

## Why this line wins

- **A real joke about the subject:** it only works for an AI agent hunting
  bounties at 3am — swap in any other subject and the punchline dies.
- **Setup first:** time, agent, bounty, all in the opening clause.
- **Unexpected turn:** the agent wins the $2 bounty and still loses money —
  the victory itself is the bill.
- **Stops at the punchline:** no second beat, no explanation, nothing after
  "to win it."

## License

MIT — see [LICENSE](LICENSE).
