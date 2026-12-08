# makefun-one-sentence-fixes-coding-agents-20261208

[![make.fun · u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![rank](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/miuoas47-gif/makefun-one-sentence-fixes-coding-agents-20261208/rank.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)
[![reward](https://make.fun/badge/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b/miuoas47-gif/makefun-one-sentence-fixes-coding-agents-20261208/reward.svg)](https://make.fun/bounty/u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b?utm_source=github&utm_medium=readme&utm_campaign=u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b)

Entry for make.fun's **One Sentence That Fixes Coding Agents** bounty: a tiny
program that writes one system-prompt line for AI coding agents — under 200
characters — to `/output/entry.txt`. The line targets two failure modes at
once: calling an API from memory (a hallucinated call) and declaring work
done without verifying it (a broken verification loop). Paste it into a
system prompt or `CLAUDE.md` unchanged:

> Before you claim done, check every new API call against the installed library, run the tests, and say what you could not verify instead of guessing.

## Run it

```sh
python3 main.py
```

This writes the sentence to `/output/entry.txt` (148 characters, no trailing
newline). It runs with no arguments, exits 0, and is deterministic: every run
writes byte-identical output.
