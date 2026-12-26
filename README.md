# Obelisk Deck Archive

A collection of Yu-Gi-Oh! TCG tournament decklists that placed in an event's top cut, kept by Destin L Mincy for Project Diaha. It is meant to grow in both directions: older lists going back as far as they can be found, and new ones as events happen.

## At a glance

- **Decks:** 11,563, from 2,113 events, 2010-06-20 to 2026-10-03.
- **Deck types:** 215 (as the source names them).
- **Placements:** 1st 1,508, 2nd 1,270, Top 4 2,312, Top 8 4,168, Top 16 798, Top 32 950, Top 64 557.
- **World Championship and its qualifiers:** 529 decks.
- **Format:** one `.ydk` file per deck, the plain-text deck format EDOPro and other simulators read.

### Decks per year

| Year | Decks |
|---|---|
| 2010 | 1 |
| 2014 | 1 |
| 2017 | 2 |
| 2019 | 1 |
| 2020 | 1 |
| 2022 | 4 |
| 2023 | 1,388 |
| 2024 | 3,721 |
| 2025 | 3,651 |
| 2026 | 2,793 |

### Most common deck types

| Deck type | Decks | Wins (1st place) |
|---|---|---|
| maliss | 862 | 105 |
| dracotail | 551 | 88 |
| snake eye | 518 | 67 |
| ryzeal | 469 | 65 |
| tenpai dragon | 454 | 49 |
| branded | 418 | 53 |
| yummy | 397 | 49 |
| ryzeal mitsurugi | 396 | 39 |
| snake eye fire king | 361 | 60 |
| kewl tune | 320 | 50 |
| vanquish soul k9 | 314 | 45 |
| mitsurugi | 308 | 29 |
| yubel | 237 | 27 |
| rescue ace | 236 | 32 |
| snake eye fiendsmith | 209 | 31 |
| unchained | 208 | 36 |
| kashtira | 200 | 29 |
| labrynth | 189 | 13 |
| tearlaments | 177 | 33 |
| purrely | 176 | 24 |
| elfnote | 169 | 19 |
| memento | 163 | 22 |
| blue eyes | 160 | 23 |
| mitsurugi yummy | 159 | 27 |
| mannadium | 135 | 18 |

## Where the lists come from

Every list so far was downloaded from [Yu-Gi-Oh! Meta](https://www.yugiohmeta.com/) (yugiohmeta.com), which records TCG top-cut decklists, through its API. Each file links to its page there. The decklists, player names and event results are theirs and the players'; this repository only collects them. Yu-Gi-Oh! is a trademark of Konami; this project is not affiliated with Konami or Yu-Gi-Oh! Meta.

## File names

Each file in `decks/` is named

```
ygometa_<deck type>_<date>_<event>_<player>_<record>.ydk
```

- `deck type`: the source's deck type, lowercase, words joined by `-`.
- `date`: the event's date, `YYYY-MM-DD`.
- `event`: the event's name, lowercase and hyphenated, cut to its first 30 characters.
- `player`: the player's name, lowercase and hyphenated, cut to its first 24 characters.
- `record`: an 8-character hexadecimal id from the download.

Only files that follow this pattern belong in the collection. `tools/build_readme.py` lists and counts only those, and reports any other file it finds.

## Inside a file

The comment lines at the top give the full names the file name shortens:

```
#created by <player>
#deck-type <deck type>
#event <event> (placement <n>)
#date <YYYY-MM-DD>
#source <the list's page on yugiohmeta.com>
#main
<one card passcode per line>
#extra
...
!side
...
```

Placement is the source's figure: `1` and `2` are first and second, `3.5` is a top-4 finish (3rd–4th), and `8`, `16`, `32` and `64` are top-8 to top-64 finishes.

## Caveats

- The lists are as published: they have not been checked against any Forbidden & Limited List.
- File names shorten or simplify names: in 5,918 decks the event in the file name differs from the full event name (cut at 30 characters, or accents and symbols dropped), and in 1,361 the player does (cut at 24 characters). The full names are in each file's header.
- 35 decks have `object-object` as the player in their file name (`[object Object]` in their header): the source gave no usable player name for them.
- Before 2023 the collection is thin so far; older lists are being added.

## Adding decks

Put the new `.ydk` files in `decks/`, named as above, then run `python tools/build_readme.py` to rebuild this README.

## All decks

The table of every deck, with columns read from the file names, is split into one page per year (per month for the bigger years), because GitHub shows only about the first 512 KB of a page and the whole table is larger than that. Each row links to its deck file.

| Period | Decks | First | Last |
|---|---|---|---|
| [2010](tables/2010.md) | 1 | 2010-06-20 | 2010-06-20 |
| [2014](tables/2014.md) | 1 | 2014-08-20 | 2014-08-20 |
| [2017](tables/2017.md) | 2 | 2017-05-20 | 2017-06-20 |
| [2019](tables/2019.md) | 1 | 2019-09-20 | 2019-09-20 |
| [2020](tables/2020.md) | 1 | 2020-02-01 | 2020-02-01 |
| [2022](tables/2022.md) | 4 | 2022-09-06 | 2022-09-06 |
| [2023](tables/2023.md) | 1,388 | 2023-03-18 | 2023-12-17 |
| [2024-01](tables/2024-01.md) | 346 | 2024-01-02 | 2024-01-28 |
| [2024-02](tables/2024-02.md) | 296 | 2024-02-03 | 2024-02-25 |
| [2024-03](tables/2024-03.md) | 491 | 2024-03-02 | 2024-03-31 |
| [2024-04](tables/2024-04.md) | 249 | 2024-04-06 | 2024-04-28 |
| [2024-05](tables/2024-05.md) | 480 | 2024-05-04 | 2024-05-26 |
| [2024-06](tables/2024-06.md) | 426 | 2024-06-01 | 2024-06-30 |
| [2024-07](tables/2024-07.md) | 148 | 2024-07-14 | 2024-07-28 |
| [2024-08](tables/2024-08.md) | 260 | 2024-08-03 | 2024-08-31 |
| [2024-09](tables/2024-09.md) | 237 | 2024-09-01 | 2024-09-29 |
| [2024-10](tables/2024-10.md) | 261 | 2024-10-05 | 2024-10-27 |
| [2024-11](tables/2024-11.md) | 275 | 2024-11-01 | 2024-11-30 |
| [2024-12](tables/2024-12.md) | 252 | 2024-12-01 | 2024-12-29 |
| [2025-01](tables/2025-01.md) | 189 | 2025-01-04 | 2025-01-26 |
| [2025-02](tables/2025-02.md) | 340 | 2025-02-01 | 2025-02-23 |
| [2025-03](tables/2025-03.md) | 377 | 2025-03-01 | 2025-03-30 |
| [2025-04](tables/2025-04.md) | 176 | 2025-04-05 | 2025-04-19 |
| [2025-05](tables/2025-05.md) | 540 | 2025-05-03 | 2025-05-31 |
| [2025-06](tables/2025-06.md) | 315 | 2025-06-01 | 2025-06-28 |
| [2025-07](tables/2025-07.md) | 211 | 2025-07-05 | 2025-07-27 |
| [2025-08](tables/2025-08.md) | 359 | 2025-08-02 | 2025-08-31 |
| [2025-09](tables/2025-09.md) | 375 | 2025-09-05 | 2025-09-28 |
| [2025-10](tables/2025-10.md) | 209 | 2025-10-03 | 2025-10-26 |
| [2025-11](tables/2025-11.md) | 342 | 2025-11-01 | 2025-11-30 |
| [2025-12](tables/2025-12.md) | 218 | 2025-12-06 | 2025-12-28 |
| [2026-01](tables/2026-01.md) | 152 | 2026-01-03 | 2026-01-11 |
| [2026-02](tables/2026-02.md) | 390 | 2026-02-01 | 2026-02-28 |
| [2026-03](tables/2026-03.md) | 341 | 2026-03-01 | 2026-03-29 |
| [2026-04](tables/2026-04.md) | 306 | 2026-04-04 | 2026-04-26 |
| [2026-05](tables/2026-05.md) | 409 | 2026-05-02 | 2026-05-31 |
| [2026-06](tables/2026-06.md) | 281 | 2026-06-06 | 2026-06-27 |
| [2026-07](tables/2026-07.md) | 131 | 2026-07-10 | 2026-07-11 |
| [2026-08](tables/2026-08.md) | 254 | 2026-08-01 | 2026-08-30 |
| [2026-09](tables/2026-09.md) | 519 | 2026-09-05 | 2026-09-27 |
| [2026-10](tables/2026-10.md) | 10 | 2026-10-03 | 2026-10-03 |
