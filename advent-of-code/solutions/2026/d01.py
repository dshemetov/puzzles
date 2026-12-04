# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""https://adventofcode.com/2026/day/1"""

from collections import Counter

import sys
import time


def parse(s: str) -> list[int]:
    return list(map(int, s.strip("\n").splitlines()))


def part_a(s: str) -> int:
    data = parse(s)
    (x, _), (y, _), (z, _) = Counter(data).most_common(3)
    return x * y * z


def part_b(s: str) -> int:
    data = parse(s)
    (x, _), (y, _), (z, _) = Counter(data).most_common()[-3:]
    return x * y * z


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(s))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
