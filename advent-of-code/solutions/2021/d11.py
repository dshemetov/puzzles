# /// script
# requires-python = ">=3.14"
# dependencies = ["numpy"]
# ///
"""Dumbo Octopus
https://adventofcode.com/2021/day/11
"""

import sys
import time
from itertools import product

import numpy as np


def part_a(s: str) -> int:
    _, flashes = run_octopus_steps(parse_input(s), 100)
    return flashes


def parse_input(s: str) -> np.ndarray:
    return np.array([list(line) for line in s.split("\n")], dtype=int)


def run_octopus_step(mat: np.ndarray) -> tuple[np.ndarray, int]:
    """
    >>> m, flashes = run_octopus_step(parse_input("11111\\n19991\\n19191\\n19991\\n11111"))
    >>> flashes, m.tolist()
    (9, [[3, 4, 5, 4, 3], [4, 0, 0, 0, 4], [5, 0, 0, 0, 5], [4, 0, 0, 0, 4], [3, 4, 5, 4, 3]])
    """
    mat = mat.copy()
    mat += 1
    n, m = mat.shape
    already_flashed = set()
    ixs_to_check = {(i, j) for i, j in product(range(n), range(m)) if mat[i, j] > 9}
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1), (1, 1), (-1, -1), (-1, 1), (1, -1)]

    while len(ixs_to_check) > 0:
        i, j = ixs_to_check.pop()
        if mat[i, j] > 9 and (i, j) not in already_flashed:
            already_flashed |= {(i, j)}
            for i_, j_ in [(i + directions[0], j + directions[1]) for directions in directions]:
                mat[i_, j_] += 1
                ixs_to_check |= {(i_, j_)}
    mat[np.where(mat > 9)] = 0
    return mat, len(already_flashed)


def run_octopus_steps(mat: np.ndarray, n: int) -> tuple[np.ndarray, int]:
    flash_counter = 0
    mat_ = mat.copy()
    for _ in range(n):
        mat_, flashes = run_octopus_step(mat_)
        flash_counter += flashes
    return mat_, flash_counter


def part_b(s: str) -> int:
    mat = parse_input(s)
    i = 1
    while True:
        mat, _ = run_octopus_step(mat)
        if (mat == 0).all():
            break
        i += 1
    return i


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(s))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
