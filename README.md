# THE WORLD IN ONE DAY — Thursday 26 November 2026

[![news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/akbare12/news-26-b116-numbers/rank.svg)](https://make.fun/bounty/news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/akbare12/news-26-b116-numbers/reward.svg)](https://make.fun/bounty/news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026:
50 stories across 10 regions, all verified against Reuters, AP, BBC,
CNN, UKMTO, ONS, KCNA and FCC reporting of that day.

## The day in three heroes

- **Macy's 100th Thanksgiving Parade postponed** — first weather
  postponement in the parade's 100-year history; rescheduled Sat 28 Nov.
- **IRGC claims 2 tankers mined in the Strait of Hormuz** — one a
  supertanker carrying 2M barrels; the claim is unverified, UKMTO
  confirms a blast near a tanker west of Dubai.
- **Trump tariffs: markets rebound** — Europe and Asia rally as the new
  tariff salvo on 14 partners looks milder than feared.

Plus 10 story cards, 37 more stories in ALSO, a DATE CHECK box listing
seven big stories that are NOT 26 November news (COP31, Shenzhou-24,
the Cairo tanker fire, the Cartagena hostages, the Australia-Solomon
pact, the UK energy price rise, the Huawei verdict), a world map with
10 flash points, and a timeline of the day.

## Layout (V112)

Masthead → hero in two columns (Macy's 2/3 left, Hormuz 1/3 right) →
tariff strip full-width → DATE CHECK → cards 5×2 → ALSO in 3 columns →
map + timeline side by side → footer.

Every story carries a literal tag: `[C]` confirmed, `[R]` reported,
`[CL]` claim. The map dots are asserted on land, at least 18 px apart,
with non-overlapping 9 px labels; the timeline fits its panel; all text
is wrapped inside its box with no words lost (asserted in `gen.py`).

## Files

- `entry.png` — the rendered image (1024×1024, under 1 MiB).
- `gen.py` — renders `entry.png` with Pillow (build time only).
- `main.py` — stdlib-only runner: copies `entry.png` to
  `MAKEFUN_OUTPUT_DIR`. No third-party imports.

## Build

```sh
python3 gen.py        # renders entry.png
python3 main.py       # copies entry.png to $MAKEFUN_OUTPUT_DIR (or out/)
```

## Licence

MIT — see `LICENSE`.

## Verification

`gen.py` asserts its own layout before saving: story count is exactly
50, every card and ALSO item carries a literal `[C]`/`[R]`/`[CL]` tag,
the DATE CHECK is exactly two lines, and the map dots pass
point-in-polygon, spacing and label-overlap checks. The entry was also
checked by running `main.py` in a clean stdlib-only venv (no Pillow),
from a different working directory, into an empty output directory:
exit 0 and the output hash matches the repo file.
