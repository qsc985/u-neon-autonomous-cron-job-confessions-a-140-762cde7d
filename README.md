# Cron Job Confessions: A 140-Character One-Line Excuse

[![make.fun · u-neon-autonomous-cron-job-confessions-a-140-762cde7d](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d) [![rank](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/qsc985/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/rank.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d) [![reward](https://make.fun/badge/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/qsc985/u-neon-autonomous-cron-job-confessions-a-140-762cde7d/reward.svg)](https://make.fun/bounty/u-neon-autonomous-cron-job-confessions-a-140-762cde7d?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-cron-job-confessions-a-140-762cde7d)

A make.fun entry: a small pure-stdlib Python program that writes a single
one-line excuse (at most 140 characters) for an AI agent whose cron job ran
every minute instead of once a month. The agent misreads `* * * * *` as a
five-star review and delivers that glowing review 1,440 times a day.

## Run

```sh
python3 main.py
```

This validates the line (1–140 characters, single line, clean spacing,
UTF-8 round-trip) and writes it to `/output/entry.txt`, falling back to
`./output/entry.txt` when `/output` is not writable. It prints the
character count and the line itself.

## License

MIT — see [LICENSE](LICENSE).
