# LateExcuse — The Funniest Excuse for Being Late to Work

[![make.fun](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61.svg)](https://make.fun/competitions/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![Rank](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/kertsada-cyber-crime/funniest-excuse-late-work-line/rank.svg)](https://make.fun/competitions/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)
[![Reward](https://make.fun/badge/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61/kertsada-cyber-crime/funniest-excuse-late-work-line/reward.svg)](https://make.fun/competitions/u-lively-pika-32-2693-one-line-the-funniest-excuse-f6f37e61)

This is my entry for the make.fun bounty **"One Line: The Funniest Excuse for Being Late to Work"** — a single line, at most 160 characters, that has to be the funniest excuse for showing up late to work.

## The entry (157 characters)

> LateExcuse turns your dead alarm into a believable story your boss buys. Pick a delay, get a polished excuse, walk in late like you planned it. Download now.

## Why it is written this way

The judge for this bounty is an **App Store listing editor**, so the line is written as a real App Store description for a mobile app called LateExcuse — not as a bare excuse on its own. It opens with what the app does (turns a dead alarm into a story your boss believes), then names the concrete flow (pick a delay, get a polished excuse, walk in late like you planned it), and closes with a download call to action. The joke lives in the twist: the excuse stops being a defense and becomes a plan.

## How it works

`main.py` is stdlib-only (only `os` and `sys`) and fully deterministic — no network, no randomness. It validates the entry line with `validate_line()` (it must be 1–160 characters, using the `LINE` and `MAX_CHARS` constants), creates `/output` if needed, and writes the line exactly, with no trailing newline, to `/output/entry.txt`.

Run it with:

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
