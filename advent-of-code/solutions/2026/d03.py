# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""https://adventofcode.com/2026/day/3"""

import ast
import inspect
import sys
import time


def parse(s: str) -> list[list[str]]:
    return [list(line) for line in s.strip("\n").splitlines()]


def points(data: list[list[str]]) -> set[tuple[int, int]]:
    return {(r, c) for r, l in enumerate(data) for c, ch in enumerate(l) if ch == "#"}


def part_a(s: str) -> int:
    data = parse(s)
    P = points(data)
    m, n = len(data), len(data[0])
    total = 0
    for p in P:
        for r in range(1, min(m - p[0], n - p[1])):
            if {(p[0] + r, p[1]), (p[0], p[1] + r), (p[0] + r, p[1] + r)} <= P:
                total += 1
    return total


def part_b(s: str) -> int:
    data = parse(s)
    P = points(data)
    m, n = len(data), len(data[0])
    total = 0
    for p1 in P:
        for p2 in P:
            if p1 == p2: continue
            dr, dc = p2[0] - p1[0], p2[1] - p1[1]
            if {(p2[0] - dc, p2[1] + dr), (p1[0] - dc, p1[1] + dr)} <= P:
                total += 1
    return total // 4


def params_for(part, extra: list[str]) -> dict:
    """The key=value arguments after the input file that this part declares as keyword parameters."""
    pairs = [arg.split("=", 1) for arg in extra]
    wanted = inspect.signature(part).parameters
    return {k: ast.literal_eval(v) for k, v in pairs if k in wanted}


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(s, **params_for(part, sys.argv[2:])))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
