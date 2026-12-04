# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""https://adventofcode.com/2026/day/2"""
from collections import Counter

import ast
import inspect
import sys
import time

INDEX_STRING = "roygbv"


def parse(s: str) -> list[int]:
    return [INDEX_STRING.index(x) for x in s.strip("\n")]


def part_a(s: str) -> int:
    data = parse(s)
    total = 0
    cur = 0
    for x in data:
        # print(x, distance(cur, x))
        total += distance(cur, x)
        cur = x
    return total


def distance(x: int, y: int) -> int:
    """An unsigned distance function on modular integers.

    d(x, y) = 6 - (x - y mod 6)
    """
    if x < y:
        return y - x
    return 6 + y - x


def part_b(s: str) -> int:
    """The main heuristics of the greedy search are:
    - you always want to move to the same symbol, since that maximizes distance
      therefore all rearrangements will contain runs of numbers
    - if the same symbol is not available, you want to move to the symbol that maximizes
      distance and that is always the symbol 'behind' you in the index, so we search
      through that; looping around in the index if you go negative
    - this greedy heuristic meets the lower bound solution, so with the frequencies
      of the elements, we have a closed form solution

    Given
      d(u,v) = (v - u) + k - k * 1[u < v]
    and a sequence c of color choices c_i
      D(c) = \\sum_{t=1}^N d(c_{t-1}, c_t) = k N - k A(c) + c_N
    (due to telescoping and c_0 = 0), where A(c) = |{t: c_{t-1} < c_t}|. This clearly
    shows that minimizing "forward moves" is key to the optimal solution and the greedy
    strategy follows exactly that. Thus the optimal greedy jumps once from 0 to the
    highest color (e.g. 5) and descends after that, so, unless your input is degenerate,
    A(c) = 1 and c_N = is the smallest non-zero color.
    """
    data = parse(s)
    d = Counter(data)
    nonzero = [k for k in d if k]
    return 6 * len(data) - (6 - min(nonzero) if nonzero else 0)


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
