[![Bounty](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127) [![Rank](https://make.fun/badge/news-image-20261127/rebahan149/news-image-20261127-frontpage-v1/rank.svg)](https://make.fun/bounty/news-image-20261127) [![Reward](https://make.fun/badge/news-image-20261127/rebahan149/news-image-20261127-frontpage-v1/reward.svg)](https://make.fun/bounty/news-image-20261127)

# THE PLANET ON FRIDAY — news-image-20261127

Entry for the make.fun bounty [news-image-20261127](https://make.fun/bounty/news-image-20261127):
"Sum up 27 November's world news in one image."

One newspaper front page carrying **36 verified stories from Friday
27 November 2026** across 7 regions — Americas · Europe · Middle East ·
Africa · South Asia · East & SE Asia · Oceania — led by the UN warning
that famine stalks 16 hunger hotspots, with Brent near a month's high
as tanker attacks bite and Trump opening the G20 door to Putin as
secondary heroes. Date check: every story was first reported that
Friday (Reuters, AP, Xinhua via Reuters, Bureau of Meteorology);
leads that failed verification were dropped.

## How it works

- `render.py` draws the page with PIL at 1024×1024 and writes the
  shipped `entry.png`.
- `main.py` copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`,
  byte for byte, on every run.

## License

MIT — see `LICENSE`.
