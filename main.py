#!/usr/bin/env python3
"""news-image-20261203 — "Sum up 3 December's world news in one image".

The entry is a program that writes one image to /output/entry.png.
This program (stdlib only, no network, deterministic) copies the
pre-rendered image bundled in this repository to /output/entry.png.

The image itself was drawn by build-20261203.py (Pillow, run at build
time, not at grading time): a 1024x1024 illustrated front page of
Thursday 3 December 2026 — 37 verified stories, 10 regions, 13 drawn
scenes, a world map with pins, and a DATE CHECK footer naming what was
kept off the page (Mauritania boat capsize 1 Dec, Spain vote 29 Nov,
Davis Cup final 29 Nov, DR Congo towns 1 Dec, Kyiv embassy blast 2 Dec).
"""
import os
import shutil

HERE = os.path.dirname(os.path.abspath(__file__))

os.makedirs('/output', exist_ok=True)
shutil.copyfile(os.path.join(HERE, 'entry.png'), '/output/entry.png')
