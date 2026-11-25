# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""Crossed Wires
https://adventofcode.com/2019/day/3
"""

import sys
import time


def part_a(s: str) -> int:
    a, b = s.strip("\n").split("\n")
    a, b = a.split(","), b.split(",")
    a_visited, b_visited = set(), set()
    a_cur, b_cur = (0, 0), (0, 0)

    for t in a:
        if t[0] == "R":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0] + 1, a_cur[1])
                a_visited.add(a_cur)
        elif t[0] == "L":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0] - 1, a_cur[1])
                a_visited.add(a_cur)
        elif t[0] == "U":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0], a_cur[1] + 1)
                a_visited.add(a_cur)
        elif t[0] == "D":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0], a_cur[1] - 1)
                a_visited.add(a_cur)

    for t in b:
        if t[0] == "R":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0] + 1, b_cur[1])
                b_visited.add(b_cur)
        elif t[0] == "L":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0] - 1, b_cur[1])
                b_visited.add(b_cur)
        elif t[0] == "U":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0], b_cur[1] + 1)
                b_visited.add(b_cur)
        elif t[0] == "D":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0], b_cur[1] - 1)
                b_visited.add(b_cur)

    m = float("inf")
    for x, y in a_visited.intersection(b_visited):
        m = min(m, abs(x) + abs(y))

    return int(m)


def part_b(s: str) -> int:
    a, b = s.strip("\n").split("\n")
    a, b = a.split(","), b.split(",")
    a_path, b_path = [], []
    a_cur, b_cur = (0, 0), (0, 0)

    for t in a:
        if t[0] == "R":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0] + 1, a_cur[1])
                a_path.append(a_cur)
        elif t[0] == "L":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0] - 1, a_cur[1])
                a_path.append(a_cur)
        elif t[0] == "U":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0], a_cur[1] + 1)
                a_path.append(a_cur)
        elif t[0] == "D":
            for _ in range(int(t[1:])):
                a_cur = (a_cur[0], a_cur[1] - 1)
                a_path.append(a_cur)

    for t in b:
        if t[0] == "R":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0] + 1, b_cur[1])
                b_path.append(b_cur)
        elif t[0] == "L":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0] - 1, b_cur[1])
                b_path.append(b_cur)
        elif t[0] == "U":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0], b_cur[1] + 1)
                b_path.append(b_cur)
        elif t[0] == "D":
            for _ in range(int(t[1:])):
                b_cur = (b_cur[0], b_cur[1] - 1)
                b_path.append(b_cur)

    m = float("inf")
    for x, y in set(a_path).intersection(set(b_path)):
        m = min(m, a_path.index((x, y)) + b_path.index((x, y)) + 2)

    return int(m)


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(s))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
