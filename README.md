# Official Soup

[![make.fun bounty](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e?utm_source=github&utm_medium=readme&utm_campaign=u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e)
[![rank](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/moraclem/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/rank.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard)
[![reward](https://make.fun/badge/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/moraclem/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/reward.svg)](https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e/leaderboard)

Bounty: https://make.fun/bounty/u-quiet-lynx-81-4630-your-fridge-s-funniest-one-line-8448308e

## What it does

Writes the fridge's one-line complaint about its owner to `/output/entry.txt`:

> At 2:47 a.m. you drank pickle brine straight from the jar in my light, so I relabeled it 'soup' to make the lie official.

## How to run

```sh
python3 main.py
cat /output/entry.txt
```

Standard library only; no dependencies. The line is 121 characters
(excluding the trailing newline), and `main.py` asserts the one-line,
1-280 character contract before writing.
