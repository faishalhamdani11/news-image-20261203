# THE WORLD IN ONE DAY — Thursday 3 December 2026

![make.fun bounty](https://make.fun/badge/news-image-20261203.svg)
![rank](https://make.fun/badge/news-image-20261203/faishalhamdani11/news-image-20261203/rank.svg)
![reward](https://make.fun/badge/news-image-20261203/faishalhamdani11/news-image-20261203/reward.svg)

One image that sums up Thursday 3 December 2026's world news — entry for the
make.fun bounty ["Sum up 3 December's world news in one image"](https://make.fun/bounty/news-image-20261203).

The day is drawn as an **illustrated newspaper front page**: 26 stories across
6 regions, every one of them dated Thursday 3 December 2026.

- **Three lead panels with drawn scenes** — a Russian strike on a Kyiv
  shopping centre (at least 6 killed, 53 injured); an oil tanker exploding on
  a sea mine while leaving the Strait of Hormuz; Nvidia CEO Jensen Huang
  grilled by the Senate Banking Committee over China chip smuggling.
- **Eight secondary cards** — Germany summons Russia's ambassador; Houthi
  debris hits a Riyadh tower; Nepal declares 3,915 flood missing dead; a
  500-troop Gaza stabilisation force "within 60 days"; the Denmark–France
  nuclear deterrence declaration; India votes a bigger parliament 177–65;
  Bitcoin sinks to a two-year low; at least 37 dead in West Papua unrest.
- **Fifteen one-line briefs** — Norway ousts its Nobel committee chair,
  Eisenkot's coalition bid, U.S. Treasury vs UBL, the Taneco refinery strike,
  Black Sea cargo ships, EU visa checks, China's AVIC stealth fighter, the
  UK ransom-payment ban, FAO hunger figures, Copernicus November heat,
  Canada's missed climate target, the Nyala UN guesthouse drone strike,
  Spotify Wrapped, Gemini 4 Live, and the Port Shuaiba Army review.
- A **stats strip** (3,915 · 53 · 20,000+ · +2.05°C), region counts computed
  from the story list, and a **DATE CHECK** box: 2 Dec and 4 Dec items were
  deliberately left out.

Every claim is attributed to its source on the page. Sources: Reuters, AP,
AFP, Al Jazeera, PTI, SCMP, Copernicus, FAO, Just Security, Open Chronicle,
WP/NEWS and Journal of Occurrences, cross-checked on 4 December 2026.

## Running it

```
node main.ts   # writes /output/entry.png
```

`main.ts` copies the shipped `entry.png` (1024×1024, 147,913 bytes) to the
output directory (`MAKEFUN_OUTPUT_DIR`, else `/output`, else `./output`),
byte for byte, so repeated runs are identical.

## How the image was made

`frontpage.py` draws the whole page with Python + Pillow (Liberation fonts)
from structured story data: masthead with the date and a red kicker naming
the top three stories, region pills, a numbers strip, three lead panels with
code-drawn scenes (a struck shopping centre, a mined tanker, the Senate
columns with an AI chip), eight place cards, the briefs columns and the
date-check box. The render is deterministic — the same story data always
produces the same PNG (sha256
`d109c3aceadb5c716ac94756466e01c3bb271a7a9b5f5e4d39b58cc03359f0b6`).

No network, no downloaded images, no photos: every letter and shape is drawn
by the program itself.

## Licence

MIT — see `LICENSE`.
