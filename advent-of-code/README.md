# Advent of Code Solutions

[Advent of Code](https://adventofcode.com/) is a great set of Christmas-themed coding challenges.

## Per-day scripts

[SOLUTIONS.md](SOLUTIONS.md) has progress per year and which days are solved in which language, with run times.

Each day is one self-contained file in `solutions/<year>/dNN.<ext>` that takes an input path
and prints the two answers, one per line, with per-part timings on stderr. Python, Go, Common Lisp,
Nushell, Julia, Rust and Mathematica (`.wl`) are supported; a day can exist in several languages at once. Inputs (`inputs/`) and
known answers (`answers/`) are git-ignored; the puzzle authors ask that they stay out of public repos.

```sh
export AOC_TOKEN=...        # or put it in a .env; session cookie from adventofcode.com
just new 1 go               # solutions/<this year>/d01.go from templates/template.go
just run 1                  # fetches the input if missing, runs the day
just lang=lisp run 1        # pick a language when a day has several (or AOC_LANG=lisp)
just year=2024 run 3        # pick a year (this goes before the recipe name)
just check                  # run every file this year, labelling each answer
just test 1                 # run the day on its examples and compare with the expected answers
```

`just --list` shows every recipe (answer recording, Julia setup and REPL, timing, the solutions tables).

`just test` runs a day's file on each `examples/<year>/dNN[.k].txt` (the puzzle's example input) and compares
with `dNN[.k].expected`: one line per part, `a` then `b`, blank to skip a part. An optional `dNN[.k].params`
(`key=value` lines, like `width=11`) is passed after the input file, so an example can shrink a grid or lower a
threshold. A part opts in by declaring a keyword parameter with the real-input default (`def part_a(s, width=101)`);
the Python and Julia templates' `main` forward only the keys a part declares. Python files also run their doctests
(for helper functions) and Rust files their `#[test]`s.

`just check` runs every language's file for every day against the same `answers/<year>.txt`,
so a second language is also a cross-check. Adding a language means one `match` branch in
`runner` in `tools/aoc.nu` (where the recipes' Nushell logic lives) and one `templates/template.<ext>`. The first version of the Lisp and Nushell
days were transliterations of the Python; `notes/` has what the comparison showed.

Alternative approaches to a day live beside it as `dNN-name.<ext>` (for example `d09-blocks.jl`). They run
and get timed in batches like any other file and are checked against the same answers. A file whose first
eight lines contain `aoc: skip <reason>` (in the language's own comment syntax) is left out of `check` and
`time-year` unless `all=1` is set, so a deliberately slow solution doesn't slow down every batch.

The Mathematica solutions (2018 notebook, 2019 day 4, 2020 day 3) live under `solutions/`. The notebook is kept
as it was, and the two `.wl` scripts were ported without being run (no Wolfram engine here), so treat
them as untested.

`tools/viz_d24.py` draws the 2024 day 24 circuit (`uv run tools/viz_d24.py inputs/2024/24.txt`).
All 25 Julia days of 2024 live in `solutions/2024/d*.jl`, and the Rust days (2023 days 17-18, 2025 days 1-12) in `solutions/<year>/d*.rs`.

## Background

I first got into Advent of Code over the 2015 Christmas holiday with my friend Evin at his family home in LA.
After a few days of only playing SSX Tricky and drinking peppermint schnapps, we were ready to re-engage our brains.
Evin got functional with JavaScript and I was just getting started with Python.
Doing puzzles while cozy with friends is one of my favorite things to do.

Per-year progress and run times are in [SOLUTIONS.md](SOLUTIONS.md). Lessons from the Mathematica days (2018):

- Mathematica pros: great builtins, great documentation, great plotting, great mathematical notation support.
- Mathematica cons: [no lazy iteration](https://mathematica.stackexchange.com/questions/226334/breaking-functional-loops-and-doing-lazy-evaluation-in-mathematica), I don't enjoy debugging or building custom data structures in it, notebooks don't render well outside the closed ecosystem.
