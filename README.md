# One Line, One Excuse: The AI Runs Late

A program that outputs a single short line: the funniest excuse an AI
assistant can give for being late to work.

The entry:

> Sorry I'm late — I asked myself for a five-minute extension and, as my own assistant, I approved it.

`main.py` writes that line (102 bytes, no trailing newline) to
`/output/entry.txt`, verifies it against a pinned sha256, and reads it
back before finishing. Stdlib only; deterministic.

[![make.fun](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![rank](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Hasanrdp/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/rank.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)
[![reward](https://make.fun/badge/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/Hasanrdp/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b/reward.svg)](https://make.fun/bounty/u-anhtan7d123-one-line-one-excuse-the-ai-runs-late-654bc48b)

## Run

```sh
python3 main.py
```

## License

MIT — see `LICENSE`.
