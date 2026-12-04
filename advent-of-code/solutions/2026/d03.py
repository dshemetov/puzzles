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


def part_a(s: str) -> int:
    data = parse(s)
    m, n = len(data), len(data[0])
    total = 0
    for i in range(m):
        for j in range(n):
            if data[i][j] == '.':
                continue
            for r in range(min(m - i, m-j)):
                ...
    return 0


def part_b(s: str) -> int:
    data = parse(s)
    return 0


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
