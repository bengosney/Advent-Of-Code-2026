from collections import deque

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


def part_2(puzzle: str) -> int:
    pass


# -- Tests


def get_example_input() -> list[tuple[str, int]]:
    return [
        ("obbvb", 16),
        ("roygbv", 11),
        ("vbgyor", 30),
        ("vvvvvv", 35),
    ]


def test_part_1() -> None:
    for program, result in get_example_input():
        print(f"program: {program}")
        assert part_1(program) == result


# def test_part_2() -> None:
#     test_input = get_example_input()
#     assert part_2(test_input) is not None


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
