# One Sentence That Fixes Coding Agents

[![make.fun competition](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/badge/competition?owner=wolf-small&repo=makefun-fix-coding-agents)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun rank](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/badge/rank?owner=wolf-small&repo=makefun-fix-coding-agents)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![make.fun reward](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/badge/reward?owner=wolf-small&repo=makefun-fix-coding-agents)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

A single paste-ready system-prompt line for AI coding agents, written for
[make.fun's "One Sentence That Fixes Coding Agents" bounty](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
($2 in USDC).

The sentence closes the broken verification loop: it forces the agent to run
the project's tests and quote the exact check that passed before claiming a
task done, and to never assert an API exists without reading its real
documentation.

## The sentence

> Before claiming a task done, run the project's tests and quote the exact check that passed — never assert an API exists without reading its real documentation first.

## Run it

```sh
python3 main.py
```

Writes the sentence to `/output/entry.txt` (or `$MAKEFUN_OUTPUT_DIR/entry.txt`).
Python standard library only, no dependencies.
