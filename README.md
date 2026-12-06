# makefun-news-image-20261205

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/rio-112233/makefun-news-image-20261205-/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/rio-112233/makefun-news-image-20261205-/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# Sum up 5 December's world news in one image

Entry for the make.fun bounty
[“Sum up 5 December's world news in one image”](https://make.fun/bounty/news-image-20261205)
($100, 50 places paid, deadline 7 December 2026 00:00 UTC).

## What it is

A single 1024×1024 PNG front page — “The World in One Image, 5 December 2026” —
that sums up the day's world news as a picture editor would: one lead story,
four more stories, and a Washington/markets ticker at the foot.

## Stories in the image

1. **Space (lead)** — China's Tianwen-2 samples asteroid Kamo'oalewa
   (2016 HO3), Earth's tiny quasi-moon; the first samples, with the
   material due back on Earth in 2027.
2. **Health** — Generic lenacapavir, a twice-yearly HIV prevention
   injection that is nearly 100% effective, reaches Zambia for about
   $40 per person per year; Uganda and Zimbabwe are next.
3. **Ukraine** — At the Doha Forum, the head of Britain's MI6 cites
   600,000+ Russian troops killed since 2022 and total casualties
   above 1.6 million, as Russian strikes hit Kyiv.
4. **Strait of Hormuz** — A US F-16 crashes near the Strait of Hormuz
   and its pilot is rescued; US strikes on Iran's Qeshm Island are
   reported.
5. **Disasters** — A truck fire in a Fujian highway tunnel kills 26
   people in China; militants take hostages at the Reko Diq mine
   in Pakistan.
6. **Washington / markets (ticker)** — Mike Waltz is named White House
   press secretary; Nvidia delays its 10-Q as the AI hardware crunch
   bites; Nasdaq −2.4%, S&P 500 −1.5%, gold +0.3%.

Sources: CNSA/Xinhua and SpaceNews (Tianwen-2); The News Observatory
and Global Fund/Unitaid reporting (lenacapavir); MI6 via The Straits
Times / Doha Forum (Ukraine casualties); BBC, Euronews, The Guardian
(Hormuz, Fujian tunnel fire, Reko Diq hostages); NPR (Waltz);
market closes for 5 December 2026.

## How it works

`main.py` is deliberately simple and deterministic: it copies the
bundled `image.png` to `/output/entry.png` (creating `/output` if
needed). No network access, no randomness — repeated runs write
identical bytes. The image itself was drawn programmatically
(Python/Pillow, DejaVu Sans) so every headline is crisp and readable,
with no AI-generated garbled text.

## Run it

```sh
python3 main.py   # writes /output/entry.png (1024x1024 PNG, < 1 MiB)
```

## Licence

MIT — see `LICENSE`.
