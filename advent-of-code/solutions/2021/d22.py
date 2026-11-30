# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""22. Reactor Reboot https://adventofcode.com/2021/day/22

Inclusion-exclusion over boxes: we keep a signed multiset of boxes whose
weighted volumes sum to the number of lit cubes.
"""

import sys
import time
import re
from collections import defaultdict

type Box = tuple[int, int, int, int, int, int]  # xlo, xhi, ylo, yhi, zlo, zhi (inclusive)

INIT_REGION: Box = (-50, 50, -50, 50, -50, 50)
LINE = re.compile(r"(on|off) x=(-?\d+)..(-?\d+),y=(-?\d+)..(-?\d+),z=(-?\d+)..(-?\d+)")


def parse(s: str) -> list[tuple[bool, Box]]:
    steps = []
    for state, *nums in LINE.findall(s):
        xlo, xhi, ylo, yhi, zlo, zhi = map(int, nums)
        steps.append((state == "on", (xlo, xhi, ylo, yhi, zlo, zhi)))
    return steps


def part_a(s: list[tuple[bool, Box]]) -> int:
    return count_lit(s, INIT_REGION)


def part_b(s: list[tuple[bool, Box]]) -> int:
    return count_lit(s)


def count_lit(steps: list[tuple[bool, Box]], region: Box | None = None) -> int:
    """Count lit cubes after all steps, optionally ignoring cubes outside `region`."""
    weights: defaultdict[Box, int] = defaultdict(int)
    for on, box in steps:
        if region is not None:
            box = intersect(box, region)
            if is_empty(box):
                continue

        # Cancel whatever the new box overlaps, then add it back if turning on.
        delta: defaultdict[Box, int] = defaultdict(int)
        for other, weight in weights.items():
            overlap = intersect(box, other)
            if not is_empty(overlap):
                delta[overlap] -= weight
        if on:
            delta[box] += 1

        for b, weight in delta.items():
            weights[b] += weight
            if weights[b] == 0:
                del weights[b]

    return sum(weight * volume(box) for box, weight in weights.items())


def intersect(a: Box, b: Box) -> Box:
    return (
        max(a[0], b[0]),
        min(a[1], b[1]),
        max(a[2], b[2]),
        min(a[3], b[3]),
        max(a[4], b[4]),
        min(a[5], b[5]),
    )


def is_empty(box: Box) -> bool:
    return box[0] > box[1] or box[2] > box[3] or box[4] > box[5]


def volume(box: Box) -> int:
    return (box[1] - box[0] + 1) * (box[3] - box[2] + 1) * (box[5] - box[4] + 1)


if __name__ == "__main__":
    data = parse(open(sys.argv[1]).read())
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(data))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
