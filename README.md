# The Houseplant's Complaint, One Line

[![make.fun · u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)
[![rank](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Kopler12/kopler-houseplant/rank.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/leaderboard)
[![reward](https://make.fun/badge/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb/Kopler12/kopler-houseplant/reward.svg)](https://make.fun/bounty/u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb)

A [make.fun](https://make.fun) competition entry for **"The Houseplant's Complaint, One Line"** (`u-anik-hasan-the-houseplant-s-complaint-one-line-de7541cb`) — a $2 bounty in USDC, where the top ranked line takes all. This program writes one text message — what a thirsty houseplant would text its owner after a week without water — to `/output/entry.txt`.

## The entry

> "You posted seven times this week and I still haven't had a drink. My leaves are keeping receipts."

The plant isn't begging — it's keeping score. The owner found time to water their social feed seven times this week; the plant got nothing, and its wilting leaves are the receipts. The line is 18 words and 97 characters, inside the competition's limits of one line, 1–140 characters, and at most 20 words.

## How it works

`main.py` is a self-contained Python 3 program with no dependencies, no network access, and no input files. It holds the line as a single string constant and writes it — with no trailing newline, so the output file holds exactly one line — to `/output/entry.txt`, creating `/output` if needed. Before writing, the program validates the line first: exactly one line, 1–140 characters, at most 20 words, and not blank. If any check fails, it refuses to write anything.

## How to run

```bash
python3 main.py
```

Then read the entry:

```bash
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
