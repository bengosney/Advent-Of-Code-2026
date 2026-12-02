from collections import deque

import pytest

from utils import no_input_skip, read_input

WAYPOINTS = "roygbvroygbvroygbvroygbvroygbvroygbvroygbvroygbv"


def get_waypoints() -> deque[str]:
    return deque([c for c in WAYPOINTS])


def part_1(puzzle: str) -> int:
    waypoints = get_waypoints()
    distance = 0
    last_distance = 0
    for step in puzzle:
        while waypoints[0] != step or distance == last_distance:
            waypoints.rotate(-1)
            distance += 1
        last_distance = distance
    return distance


def distance_to(waypoints: deque[str], step: str) -> int:
    distance = 0
    last_distance = 0
    while waypoints[0] != step or distance == last_distance:
        waypoints.rotate(-1)
        distance += 1
    waypoints.rotate(distance)

    return distance


def part_2(puzzle: str) -> int:
    waypoints = get_waypoints()
    program = list(puzzle)
    new_program = ""
    for _ in range(len(program)):
        left = set(program)
        best = ""
        best_d = 0
        for step in left:
            d = distance_to(waypoints, step)
            if d > best_d:
                best = step
                best_d = d
        program.remove(best)
        new_program += best

    return part_1(new_program)


# -- Tests


EXAMPLES_PART_1 = [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35),
]


@pytest.mark.parametrize("program, expected", EXAMPLES_PART_1)
def test_part_1(program: str, expected: int) -> None:
    assert part_1(program) == expected


EXAMPLES_PART_2: list[tuple[str, int]] = [
    ("rybryb", 32),
    ("vrvbvg", 33),
    ("groovyyoyo", 55),
    ("roygbvroygbvroygbv", 103),
]


@pytest.mark.parametrize("program, expected", EXAMPLES_PART_2)
def test_part_2(program: str, expected: int) -> None:
    assert part_2(program) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 3790


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
