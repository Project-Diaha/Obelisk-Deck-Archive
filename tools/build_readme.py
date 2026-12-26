"""Rebuild README.md and the deck tables in tables/ from the deck files in decks/.

Run from the repository root after adding or removing decks:

    python tools/build_readme.py

Only files whose names follow the convention below are counted and listed;
any other file in decks/ is reported and left out.
"""

import collections
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
DECKS = ROOT / "decks"
NAME = re.compile(
    r"^ygometa_(?P<type>[a-z0-9-]+)_(?P<date>\d{4}-\d{2}-\d{2})_(?P<event>[a-z0-9-]+)"
    r"_(?P<player>[a-z0-9-]+)_(?P<record>[0-9a-f]{8})\.ydk$"
)
PLACEMENT = re.compile(r"\(placement ([^)]*)\)")
PLACE_NAMES = {"1": "1st", "2": "2nd", "3.5": "Top 4", "8": "Top 8", "16": "Top 16", "32": "Top 32", "64": "Top 64"}


LIMIT = 450_000


def table_page(name, rows):
    lines = [f"# Obelisk Deck Archive: {name}", "",
             f"{len(rows):,} decks, sorted by date. Columns are read from the file names; words are shown "
             "with spaces for hyphens. [Back to the README](../README.md).", "",
             "| Date | Deck type | Event | Player | Record |", "|---|---|---|---|---|"]
    for r in rows:
        lines.append(f"| {r['date']} | {words(r['type'])} | {words(r['event'])} | {words(r['player'])} "
                     f"| [{r['record']}](../decks/{r['file']}) |")
    lines.append("")
    return "\n".join(lines)


def words(slug):
    return slug.replace("-", " ")


def slug(s):
    return re.sub(r"[^a-z0-9]+", "-", s.lower()).strip("-")


def header(text, key):
    m = re.search(rf"^#{key} (.*)$", text, re.M)
    return m.group(1).strip() if m else ""


def main():
    rows, skipped = [], []
    for path in sorted(DECKS.iterdir()):
        m = NAME.match(path.name)
        if not m:
            skipped.append(path.name)
            continue
        text = path.read_text(encoding="utf-8", errors="replace")
        event = header(text, "event")
        p = PLACEMENT.search(event)
        rows.append(dict(m.groupdict(), file=path.name, placement=p.group(1) if p else "",
                         event_full=PLACEMENT.sub("", event).strip(), player_full=header(text, "created by")))
    rows.sort(key=lambda r: (r["date"], r["type"], r["event"], r["player"], r["record"]))

    years = collections.Counter(r["date"][:4] for r in rows)
    types = collections.Counter(r["type"] for r in rows)
    places = collections.Counter(r["placement"] for r in rows)
    events = {(r["date"], r["event_full"]) for r in rows}
    wins = [r for r in rows if r["placement"] == "1"]
    win_types = collections.Counter(r["type"] for r in wins)
    wcq = [r for r in rows if "world championship" in r["event_full"].lower()]
    cut_event = sum(1 for r in rows if slug(r["event_full"]) != r["event"])
    cut_player = sum(1 for r in rows if slug(r["player_full"]) != r["player"])
    odd_player = sum(1 for r in rows if r["player"] == "object-object")

    out = []
    w = out.append
    w("# Obelisk Deck Archive")
    w("")
    w("A collection of Yu-Gi-Oh! TCG tournament decklists that placed in an event's top cut, "
      "kept by Destin L Mincy for Project Diaha. It is meant to grow in both directions: older lists "
      "going back as far as they can be found, and new ones as events happen.")
    w("")
    w("## At a glance")
    w("")
    w(f"- **Decks:** {len(rows):,}, from {len(events):,} events, {rows[0]['date']} to {rows[-1]['date']}.")
    w(f"- **Deck types:** {len(types):,} (as the source names them).")
    w(f"- **Placements:** " + ", ".join(
        f"{PLACE_NAMES.get(k, k)} {v:,}" for k, v in sorted(places.items(), key=lambda kv: float(kv[0] or 999))) + ".")
    w(f"- **World Championship and its qualifiers:** {len(wcq):,} decks.")
    w("- **Format:** one `.ydk` file per deck, the plain-text deck format EDOPro and other simulators read.")
    w("")
    w("### Decks per year")
    w("")
    w("| Year | Decks |")
    w("|---|---|")
    for y in sorted(years):
        w(f"| {y} | {years[y]:,} |")
    w("")
    w("### Most common deck types")
    w("")
    w("| Deck type | Decks | Wins (1st place) |")
    w("|---|---|---|")
    for t, n in types.most_common(25):
        w(f"| {words(t)} | {n:,} | {win_types.get(t, 0):,} |")
    w("")
    w("## Where the lists come from")
    w("")
    w("Every list so far was downloaded from [Yu-Gi-Oh! Meta](https://www.yugiohmeta.com/) "
      "(yugiohmeta.com), which records TCG top-cut decklists, through its API. Each file links "
      "to its page there. The decklists, player names and event results are theirs and the players'; "
      "this repository only collects them. Yu-Gi-Oh! is a trademark of Konami; this project is not "
      "affiliated with Konami or Yu-Gi-Oh! Meta.")
    w("")
    w("## File names")
    w("")
    w("Each file in `decks/` is named")
    w("")
    w("```")
    w("ygometa_<deck type>_<date>_<event>_<player>_<record>.ydk")
    w("```")
    w("")
    w("- `deck type`: the source's deck type, lowercase, words joined by `-`.")
    w("- `date`: the event's date, `YYYY-MM-DD`.")
    w("- `event`: the event's name, lowercase and hyphenated, cut to its first 30 characters.")
    w("- `player`: the player's name, lowercase and hyphenated, cut to its first 24 characters.")
    w("- `record`: an 8-character hexadecimal id from the download.")
    w("")
    w("Only files that follow this pattern belong in the collection. `tools/build_readme.py` lists and "
      "counts only those, and reports any other file it finds.")
    w("")
    w("## Inside a file")
    w("")
    w("The comment lines at the top give the full names the file name shortens:")
    w("")
    w("```")
    w("#created by <player>")
    w("#deck-type <deck type>")
    w("#event <event> (placement <n>)")
    w("#date <YYYY-MM-DD>")
    w("#source <the list's page on yugiohmeta.com>")
    w("#main")
    w("<one card passcode per line>")
    w("#extra")
    w("...")
    w("!side")
    w("...")
    w("```")
    w("")
    w("Placement is the source's figure: `1` and `2` are first and second, `3.5` is a top-4 finish "
      "(3rd–4th), and `8`, `16`, `32` and `64` are top-8 to top-64 finishes.")
    w("")
    w("## Caveats")
    w("")
    w("- The lists are as published: they have not been checked against any Forbidden & Limited List.")
    w(f"- File names shorten or simplify names: in {cut_event:,} decks the event in the file name differs from "
      f"the full event name (cut at 30 characters, or accents and symbols dropped), and in {cut_player:,} the "
      "player does (cut at 24 characters). The full names are in each file's header.")
    w(f"- {odd_player} decks have `object-object` as the player in their file name (`[object Object]` in their "
      "header): the source gave no usable player name for them.")
    w("- Before 2023 the collection is thin so far; older lists are being added.")
    w("")
    w("## Adding decks")
    w("")
    w("Put the new `.ydk` files in `decks/`, named as above, then run `python tools/build_readme.py` "
      "to rebuild this README.")
    w("")
    # GitHub stops rendering a Markdown file at about 512 KB, so the full table is split into files under
    # tables/, one per year, or one per month for a year too big for one file.
    tables = ROOT / "tables"
    tables.mkdir(exist_ok=True)
    for old in tables.glob("*.md"):
        old.unlink()
    parts = []
    by_year = collections.defaultdict(list)
    for r in rows:
        by_year[r["date"][:4]].append(r)
    for year, yrows in sorted(by_year.items()):
        text = table_page(year, yrows)
        if len(text.encode("utf-8")) <= LIMIT:
            parts.append((year, yrows, text))
            continue
        by_month = collections.defaultdict(list)
        for r in yrows:
            by_month[r["date"][:7]].append(r)
        for month, mrows in sorted(by_month.items()):
            parts.append((month, mrows, table_page(month, mrows)))
    for name, prow, text in parts:
        (tables / f"{name}.md").write_text(text, encoding="utf-8", newline="\n")

    w("## All decks")
    w("")
    w("The table of every deck, with columns read from the file names, is split into one page per year "
      "(per month for the bigger years), because GitHub shows only about the first 512 KB of a page and "
      "the whole table is larger than that. Each row links to its deck file.")
    w("")
    w("| Period | Decks | First | Last |")
    w("|---|---|---|---|")
    for name, prow, text in parts:
        w(f"| [{name}](tables/{name}.md) | {len(prow):,} | {prow[0]['date']} | {prow[-1]['date']} |")
    w("")
    (ROOT / "README.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
    print(f"{len(rows)} decks listed in {len(parts)} table pages; {len(skipped)} other files left out")
    for s in skipped:
        print("  left out:", s, file=sys.stderr)


if __name__ == "__main__":
    main()
