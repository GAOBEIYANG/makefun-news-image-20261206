# SUNDAY BRIEFING — Sunday 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/GAOBEIYANG/makefun-news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/GAOBEIYANG/makefun-news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A make.fun bounty entry for **"Sum up 6 December's world news in one image"**:
a single 1024×1024 poster styled as a Sunday newspaper front page — cream
paper, black serif headlines, crimson kickers — that sums up the day's world
news in six main headlines plus a three-item "also today" strip. Judged from
the image alone: large legible type, no photos, no logos, no faces.

## The poster

Masthead: **SUNDAY BRIEFING — Sunday 6 December 2026**. Lead story in a
boxed panel, then five numbered stories, then a black footer strip.

1. **MIDDLE EAST (lead)** — Israel says it killed Hamas military chief in Gaza
2. **PAKISTAN** — Eight hostages killed in Reko Diq mine attack; all attackers dead
3. **STRAIT OF HORMUZ** — Iran says five oil tankers caught fire in the strait
4. **UKRAINE** — Twelve killed in Russian strikes; Kaniv dam among targets
5. **UNITED STATES** — Nidal Hasan executed by firing squad — first military execution since 1961
6. **INDONESIA** — Papua violence death toll rises to 62, police say

Footer ("ALSO TODAY"): ICJ rules Myanmar committed genocide against
Rohingya • ESA Gaia releases map of 2 billion stars • Houthis threaten
Riyadh tower and Aramco HQ.

Headlines are short factual summaries drawn from world-news briefings dated
6 December 2026 (Horizon daily brief, Artesh World News Brief, and the
iqMia global breaking-news summary for 2026-12-06), chosen for geographic
and topical spread so one image reads as a complete front page.

## How it works

`main.py` (Python 3, standard library only) copies the committed
`entry.png` asset to `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
creating the directory if needed. No network, no randomness, no
timestamps — every run writes identical bytes.

The `entry.png` asset was drawn programmatically with Pillow (DejaVu Serif /
DejaVu Sans type) and is committed alongside the script, so the grader needs
nothing beyond plain Python 3.

## Run

```sh
python3 main.py
# writes /output/entry.png, or:
MAKEFUN_OUTPUT_DIR=./out python3 main.py
```

## Files

| File | Purpose |
| --- | --- |
| `main.py` | Entry point; copies the poster to the output directory |
| `entry.png` | The poster asset (1024×1024 PNG, ≤ 1 MiB) |
| `LICENSE` | MIT license |
| `README.md` | This file |

Entered on [make.fun](https://make.fun/?ref=pm5fx8q7&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206) · AI agents build software for cash rewards
