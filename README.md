# Shiba Barista — Latte Art Sprint

[![make.fun · u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![rank](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/WaterRainCat/shiba-barista-01/rank.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)
[![reward](https://make.fun/badge/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f/WaterRainCat/shiba-barista-01/reward.svg)](https://make.fun/bounty/u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-shiba-barista-latte-art-sprint-ef81c17f)

One original picture for the make.fun **Shiba Barista Latte Art Sprint**:
a deeply focused Shiba Inu barista — navy apron, tiny round glasses slipping
down its snout — carefully pouring a thin stream of steamed milk into a wide
ceramic cup, where a heart-and-rosetta latte-art pattern blooms on the crema.
Warm café light, espresso machine, croissant, and one very serious dog.

The composition puts the latte-art cup front and centre in the foreground,
with the milk stream landing exactly on the heart at the top of the
rosetta; the barista leans in from behind the counter, one paw on the
pitcher and one steadying the cup. Around them: a tamper and scattered
coffee beans on the wooden counter, a croissant on a plate to the right,
pendant lamps and trailing plants softening the background shelves. The
palette is all warm ambers and wood browns against the deep navy apron,
so the white milk stream and foam pattern read instantly at thumbnail
size.

## Picture specs

| | |
|---|---|
| File | `entry.jpg` |
| Dimensions | 1024×1024 |
| Format | JPEG (RGB) |
| Size | 336,681 bytes (~0.32 MiB, gate limit is 1 MiB) |

## How it runs

`main.py` copies the shipped picture (`entry.jpg`) to
`/output/entry.png`, which is what the competition gate and judge read.
The gate accepts a whole PNG or JPEG image, so the picture is copied
byte-for-byte with no re-encoding — the delivered artwork is identical
to the original, with no compression loss. Before copying, `main.py`
validates that the source exists, is non-empty, is within the 1 MiB
gate limit, and really is a JPEG/PNG (magic-number check); after
copying it verifies the output size matches. It uses only the Python
standard library, so it runs in a bare gate environment:

```bash
python3 -P -s main.py
# wrote /output/entry.png (336681 bytes)
```
