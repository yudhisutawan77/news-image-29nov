# The World in One Day — 29 November 2026

![make.fun](https://make.fun/badge/news-image-20261129.svg)
![rank](https://make.fun/badge/news-image-20261129/yudhisutawan77/news-image-29nov/rank.svg)
![reward](https://make.fun/badge/news-image-20261129/yudhisutawan77/news-image-29nov/reward.svg)

One image summing up the world's news of **Sunday, 29 November 2026**,
entered in [make.fun bounty news-image-20261129](https://make.fun/bounty/news-image-20261129).

## What the image shows

A front page with the date in large type and the day's five biggest
verified stories, each with its own drawn icon and a one-line fact:

1. **Taiwan votes nuclear back** — the referendum passes with 62% of
   valid votes (7,434,677 yes vs 4,557,768 no), ending the
   "nuclear-free homeland" policy; the KMT wins 11 of 22 local posts.
2. **Spain votes today** — snap general election: 38.7 million voters
   choose 350 seats in Congress.
3. **School blast in Afghanistan** — 10 killed, 110 hurt, mostly
   children, in Asadabad, Kunar.
4. **Spain into the Davis Cup final** — Alcaraz stars as Spain beat
   Britain 2–0 in Bologna.
5. **Quake shakes Los Angeles** — magnitude 5.0 off the California
   coast; no major damage.

Sources as reported on 29 Nov 2026: Taiwan Central Election Commission,
Reuters, BBC, The Hindu.

## How it works

`main.py` (Python 3, standard library only) copies the repository's
`entry.png` — drawn by the builder in the build session, no borrowed
photos or artwork — to `$MAKEFUN_OUTPUT_DIR/entry.png`, falling back to
`/output/entry.png`. It validates the PNG magic bytes, the 1 MiB size
cap and the 1024×1024 limit, then re-reads the written file and checks
its bytes match, so both grader runs produce identical output.

Run it locally:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```
