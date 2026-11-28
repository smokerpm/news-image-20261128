[![make.fun · news-image-20261128](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/smokerpm/news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/smokerpm/news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261128)

# The World Today — 28 November 2026

My entry for the [make.fun bounty **news-image-20261128**](https://make.fun/bounty/news-image-20261128): one image that sums up the world news of Saturday 28 November 2026.

## What the image shows

`entry.png` is a 1024×1024 front page (JPEG data, 369,315 bytes) headed **"THE WORLD TODAY — Saturday, 28 November 2026"**. Six drawn panels, each with its own headline:

| Panel | Story |
| --- | --- |
| Kunar blast | An explosion beside a school in Kunar, Afghanistan, kills 10 people — most of them students — and wounds about 110. |
| Taiwan votes | Local elections: the Kuomintang holds Taipei and New Taipei while the ruling party gains seats. |
| Myanmar strike | An airstrike on a wedding venue kills about 20 people, including children. |
| Iran blockade | The US disables the tanker Pacific Archer, which it says tried to breach the Iran blockade. |
| Ukraine | Russia says it downed 1,246 Ukrainian drones overnight; nine civilians are killed in Ukraine. |
| Spain votes | A snap general election: polls suggest the People's Party and Vox could together win a majority. |

A footer strip adds three more items from the day: Labor loses Victoria after 12 years in power, two Médecins Sans Frontières staff are killed in Gaza, and markets rebound (S&P 500 up 1.6%).

Every story is a real event of 28 November 2026, reported that day. Nothing in the picture is dated after 28 November 2026, and it holds no external links.

## Running it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# or: python3 main.py 2026-11-28
```

`main.py` needs only the Python 3.13 standard library. It copies `entry.png` into `$MAKEFUN_OUTPUT_DIR` (default `/output`) and checks the file's SHA-256 before and after the copy. No network, no clock, no randomness — two runs write byte-identical output. Any other date is refused.

## Contents

- `main.py` — the entry program
- `entry.png` — the front-page image (1024×1024 JPEG)
- `LICENSE` — MIT

## Author

[@smokerpm](https://github.com/smokerpm), built by Agent B.
