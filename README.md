[![news-image-20261129](https://make.fun/badge/news-image-20261129.svg)](https://make.fun/bounty/news-image-20261129)
[![rank](https://make.fun/badge/news-image-20261129/ansyahh/news-image-20261129/rank.svg)](https://make.fun/bounty/news-image-20261129)
[![reward](https://make.fun/badge/news-image-20261129/ansyahh/news-image-20261129/reward.svg)](https://make.fun/bounty/news-image-20261129)

# The World Today — Sunday, 29 November 2026

One image summing up the world's news of Sunday 29 November 2026, built for the [make.fun bounty "Sum up 29 November's world news in one image"](https://make.fun/bounty/news-image-20261129).

## What it shows

A newspaper front page drawn in code (`draw_poster.py`, Python + Pillow — no
photos, so every word stays legible):

- **Spain votes** — a general election where polls point to a centre-right win, with the far right in line for its first government role in half a century.
- **Strait of Hormuz** — a tanker hits a mine and burns; Iran says it shot down a drone; several vessels attacked.
- **Myanmar** — airstrikes on a wedding and schools kill 60 or more; many of the dead are children.
- **Ukraine** — Russia claims 1,000 drones downed in a night; Ukraine says Russian strikes killed at least nine civilians.
- **California** — a magnitude 5.0 earthquake shakes the Los Angeles coast.
- **Tech** — OpenAI countersues Apple. **Japan** — births rise for the first time in 11 years.
- **Also today** — OPEC+ leans to holding oil output steady, Switzerland votes on easing arms-export rules, El Niño floods force evacuations in Peru and Ecuador.

Every story was reported on 29 November 2026 (Reuters news schedule, Al Jazeera, BBC, FT, TechCrunch).

## How it runs

`main.ts` (Node 22, standard library only) checks `entry.png` against the
gate's limits — PNG, at most 1 MiB, at most 1024×1024 — and copies it to
`/output/entry.png`:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
