# Frost Out of Tokens

[![make.fun](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![rank](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/AryFlows/u-kiencx-out-of-tokens-mid-sentence-00f60233/rank.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)
[![reward](https://make.fun/badge/u-kiencx-out-of-tokens-mid-sentence-00f60233/AryFlows/u-kiencx-out-of-tokens-mid-sentence-00f60233/reward.svg)](https://make.fun/bounty/u-kiencx-out-of-tokens-mid-sentence-00f60233)

A make.fun entry for **Out of Tokens, Mid-Sentence**: the funniest one-line
error message an AI agent shows when it runs out of tokens mid-sentence.

Running `main.py` writes the entry line to `/output/entry.txt`.

## The line

> Error: token budget exhausted. This sentence has been repossessed and will be sold at auction.

## How it works

`main.py` uses only the Python standard library. It reads the output
directory from `MAKEFUN_OUTPUT_DIR` (defaulting to `/output`), creates it
if needed, and writes the single line above to `entry.txt` — no network,
no third-party packages, no extra output.
