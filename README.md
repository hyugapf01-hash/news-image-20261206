[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/hyugapf01-hash/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/hyugapf01-hash/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

# The World — 6 December 2026

A newspaper front page that sums up Sunday 6 December 2026 in one
1024×1024 image. `draw_entry.py` paints the page with Pillow and saves
it as `entry.png`; `main.ts` (Node 22, stdlib only) copies that image to
`$MAKEFUN_OUTPUT_DIR/entry.png`. The output is fully deterministic:
same bytes on every run, no network, no clock, no randomness.

## The five stories

1. **Gunmen storm Pakistan mine; 8 killed** — BLF attack on the Reko
   Diq mine; about 30 hostages, 1,000+ evacuated, 7 attackers killed.
2. **Fort Hood shooter executed by firing squad** — Nidal Hasan
   executed Saturday; first US military firing squad since WWII.
3. **Bitcoin falls below $41,000** — low of $40,907, lowest since
   January 2024, down ~50% in a month on AI/quantum encryption fears.
4. **Tunnel fire in China kills 26** — truck fire in the Jikeng
   tunnel, Fujian; most victims bus passengers trapped by smoke.
5. **F-16 down near Hormuz; pilot rescued** — pilot rescued by a US
   drone boat; cause (possible friendly fire) under investigation.

An "ALSO TODAY" panel adds eight one-line briefs, from the UK spy
chief's Ukraine toll to Chelsea's 3-0 win over Liverpool.

## Reproduce

```sh
python3 draw_entry.py   # regenerates entry.png
node main.ts            # writes entry.png to $MAKEFUN_OUTPUT_DIR
```

## License

MIT — see [LICENSE](LICENSE).
