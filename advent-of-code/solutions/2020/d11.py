# /// script
# requires-python = ">=3.14"
# dependencies = []
# ///
"""https://adventofcode.com/2020/day/11"""

import sys
import time
from collections.abc import Iterable
from copy import deepcopy
from itertools import product


def part_a(s: str) -> int:
    state = string_to_array(s)
    return count_occupied_seats(update_state_until_fixed(state, "nearby"))


def string_to_array(s: str) -> list[list[str]]:
    return [list(x) for x in s.strip("\n").split("\n")]


def count_occupied_seats(state: list[list[str]]) -> int:
    return sum(1 for row in state for x in row if x == "#")


def update_state_until_fixed(state: list[list[str]], method: str) -> list[list[str]]:
    current_state = deepcopy(state)
    next_state = deepcopy(state)
    no_changes = False
    while no_changes is False:
        no_changes = True
        newly_occupied_seats, newly_vacant_seats = find_seats_to_update(current_state, method)
        for i, j in newly_occupied_seats:
            next_state[i][j] = "#"
            no_changes = False
        for i, j in newly_vacant_seats:
            next_state[i][j] = "L"
            no_changes = False
        current_state = deepcopy(next_state)
    return next_state


def find_seats_to_update(state: list[list[str]], method: str) -> list[list[str]]:
    if method == "nearby":
        newly_occupied_seats = ((i, j) for i, j in get_empty_seats(state) if check_nearby_seats_empty(i, j, state))
        newly_vacant_seats = ((i, j) for i, j in get_occupied_seats(state) if check_nearby_seats_crowded(i, j, state))
    if method == "visible":
        newly_occupied_seats = ((i, j) for i, j in get_empty_seats(state) if check_visible_seats_empty(i, j, state))
        newly_vacant_seats = ((i, j) for i, j in get_occupied_seats(state) if check_visible_seats_crowded(i, j, state))
    return newly_occupied_seats, newly_vacant_seats


def get_empty_seats(state: list[list[str]]) -> Iterable[tuple[int, int]]:
    n, m = len(state), len(state[0])
    for i, j in product(range(n), range(m)):
        if state[i][j] == "L":
            yield i, j


def get_occupied_seats(state: list[list[str]]) -> Iterable[tuple[int, int]]:
    n, m = len(state), len(state[0])
    for i, j in product(range(n), range(m)):
        if state[i][j] == "#":
            yield i, j


def check_nearby_seats_empty(i: int, j: int, state: list[list[str]]) -> bool:
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    n, m = len(state), len(state[0])
    for i_, j_ in [(i + di, j + dj) for di, dj in directions if 0 <= i + di < n and 0 <= j + dj < m]:
        if state[i_][j_] == "#":
            return False
    return True


def check_nearby_seats_crowded(i: int, j: int, state: list[list[str]]) -> bool:
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (-1, -1), (1, -1), (-1, 1)]
    n, m = len(state), len(state[0])
    visible_seats = 0
    for i_, j_ in [(i + di, j + dj) for di, dj in directions if 0 <= i + di < n and 0 <= j + dj < m]:
        if state[i_][j_] == "#":
            visible_seats += 1
            if visible_seats >= 4:
                return True
    return False


def check_visible_seats_empty(i: int, j: int, state: list[list[str]]) -> bool:
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    for di, dj in directions:
        if "#" == get_first_visible_object(i, j, di, dj, state):
            return False
    return True


def check_visible_seats_crowded(i: int, j: int, state: list[list[str]]) -> bool:
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0), (1, 1), (1, -1), (-1, 1), (-1, -1)]
    visible_seats = 0
    for di, dj in directions:
        if "#" == get_first_visible_object(i, j, di, dj, state):
            visible_seats += 1
            if visible_seats >= 5:
                return True
    return False


def get_first_visible_object(i: int, j: int, di: int, dj: int, state: list[list[str]]) -> str:
    n, m = len(state), len(state[0])
    i_, j_ = i + di, j + dj
    while (0 <= i_ < n) and (0 <= j_ < m):
        v = state[i_][j_]
        if v == "#":
            return "#"
        if v == "L":
            return "L"
        i_, j_ = i_ + di, j_ + dj
    return "."


def part_b(s: str) -> int:
    state = string_to_array(s)
    return count_occupied_seats(update_state_until_fixed(state, "visible"))


if __name__ == "__main__":
    s = open(sys.argv[1]).read()
    for part in (part_a, part_b):
        t = time.perf_counter()
        print(part(s))
        print(f"{part.__name__}: {time.perf_counter() - t:.4f}s", file=sys.stderr)
