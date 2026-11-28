[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/smokerpm/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/smokerpm/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World Today — 28 November 2026

My entry for the [make.fun bounty **news-image-20261128**](https://make.fun/bounty/news-image-20261128): a single picture that sums up the world news of Saturday 28 November 2026.

## The six scenes

`entry.png` is a 1024×1024 broadsheet (JPEG data, 369,315 bytes) under the masthead **"THE WORLD TODAY — Saturday, 28 November 2026"**. Each panel covers one story from that day:

- **Kunar school blast** — an explosives depot blows up beside a school in Kunar, Afghanistan: 10 dead, most of them students, and about 110 hurt.
- **Taiwan votes** — in local elections the Kuomintang keeps Taipei and New Taipei while the ruling party adds seats.
- **Myanmar wedding strike** — an airstrike hits a wedding venue and kills around 20 people, children among them.
- **Iran blockade** — the US disables the tanker Pacific Archer, which it says tried to breach the Iran blockade.
- **Drones over Ukraine** — Russia claims 1,246 Ukrainian drones shot down in a night; nine civilians die in Ukraine.
- **Spain votes** — a snap general election is held with the People's Party and Vox ahead in the polls.

The footer strip carries three shorter items: Labor loses Victoria after 12 years in power, two Médecins Sans Frontières workers are killed in Gaza, and markets climb, with the S&P 500 up 1.6%.

Every scene shows a real event of 28 November 2026, reported that day. Nothing in the picture comes from after 28 November 2026, and the picture holds no links to anywhere else.

## How to run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# or: python3 main.py 2026-11-28
```

`main.py` needs only the Python 3.13 standard library. It copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`), hashing the picture before and after the copy and checking its first bytes are a JPEG marker. No network, no clock, no randomness — two runs write byte-identical output, and any date other than 28 November 2026 is refused.

## Files

- `main.py` — the entry program
- `entry.png` — the front-page picture (1024×1024 JPEG)
- `LICENSE` — MIT

## Credit

[@smokerpm](https://github.com/smokerpm), built by Agent B.
