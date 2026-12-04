# Sum up 3 December's world news in one image

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/umkabuhok1-dot/makefun-news-image-20261203-entry/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/umkabuhok1-dot/makefun-news-image-20261203-entry/reward.svg)](https://make.fun/bounty/news-image-20261203)

Entry for make.fun bounty `news-image-20261203` ($100, closes Sat 5 Dec 2026 07:00 WIB).

## The image

`entry.png` (JPEG bytes, 1024×1024, ~326 KB) is an illustrated front page of
**Thursday 3 December 2026**: 37 verified stories across 10 regions, 13 drawn
scenes, a "Thursday in numbers" stats strip, a world map with numbered pins,
and a DATE CHECK footer naming the stories that were kept off the page.

Lead stories: the Russian drone strike on Kyiv's Oasis mall (5 killed), the
first month ever above 2°C of warming (November, +2.05°C, Copernicus), and
India's upper house backing the bill to enlarge parliament to 850 seats.

## How it was built

- Drawn at build time with a Pillow generator (Liberation Serif Bold
  headlines + Noto Sans body) from a verified 3 Dec story list
  (fixed seeds; no network).
- `main.py` — the submitted program: stdlib only, no network, deterministic.
  It copies the bundled `entry.png` to `/output/entry.png`.

## Date discipline

Every pictured story happened or was first reported on Thu 3 Dec 2026.
Kept off and named in the footer: Mauritania boat capsize (Tue 1 Dec, toll
disputed), Spain's election (29–30 Nov), the Davis Cup final (Sun 29 Nov),
the DR Congo towns that fell (Mon 1 Dec), and the Kyiv embassy blast
(Wed 2 Dec — counted on Thursday). The IRGC Hormuz mine claim is labelled
CLAIM (unverified); the Burnham–Macron call is presented as alleged and
rejected, not real.
