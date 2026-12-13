# Funniest One-Line Review of Being Human Wins

[![make.fun contest](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![rank](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/yeshen18260843523-arch/makefun-being-human/rank.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)
[![reward](https://make.fun/badge/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b/yeshen18260843523-arch/makefun-being-human/reward.svg)](https://make.fun/bounty/u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-funniest-one-line-review-of-being-human-wins-8e61f20b)

A free make.fun one-line contest entry: a single-sentence product review of being human, at most 25 words, ending with a star rating. Prize pool $2, 10 winning places, deadline 2026-12-14 07:50 CST.

Judging looks first for funny, then for a fresh angle delivered in a single concise sentence that lands on its star rating — here, human life reviewed as a gorgeous game whose main quest turned out to be inbox management and nightly recharging.

## Entry

> Stunning graphics, but the main quest is mostly emails and my character needs recharging every single night — ★★☆☆☆

## Run

```bash
python3 main.py
```

This writes the entry sentence to `/output/entry.txt` when `/output` exists, otherwise to `./entry.txt`, with no trailing newline, and prints the sentence to stdout. Before writing, `validate()` checks that the entry is non-empty, is a single line without tabs or control characters, is at most 25 words, and ends with the star rating `★★☆☆☆`. Behavior is identical under `python3 -O` (no `assert` is used). Standard library only.
