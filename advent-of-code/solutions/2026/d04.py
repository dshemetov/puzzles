# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""https://adventofcode.com/2026/day/4"""

import ast
import inspect
import sys
import time


def parse(s: str):
    return s.strip("\n").splitlines()


def fits(known: list[tuple[int, str]], p: int) -> bool:
    seen: dict[int, str] = {}
    for i, c in known:
        if seen.setdefault(i % p, c) != c:
            return False
    return True


def solve(lines: list[str]) -> int:
    total = 0
    for line in lines:
        known = [(i, c) for i, c in enumerate(line) if c != "?"]
        n = len({c for _, c in known})
        if n == 0:
            total += 1
            continue

        while not fits(known, n):
            n += 1

        total += n
    return total


def part_a(data: list[str]) -> int:
    return solve(data)


def part_b(data: list[str]) -> int:
    data = ["".join(data)]
    return solve(data)


def params_for(part, extra: list[str]) -> dict:
    """The key=value arguments after the input file that this part declares as keyword parameters."""
    pairs = [arg.split("=", 1) for arg in extra]
    wanted = inspect.signature(part).parameters
    return {k: ast.literal_eval(v) for k, v in pairs if k in wanted}


if __name__ == "__main__":
    data = parse(open(sys.argv[1]).read())
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(data, **params_for(part, sys.argv[2:])))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
