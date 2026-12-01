from collections import Counter
from math import prod

from utils import no_input_skip, read_input


def get_counts(puzzle: str) -> list[int]:
    numbers = map(int, puzzle.splitlines())
    return [v for v, _ in Counter(numbers).most_common()]


def part_1(puzzle: str) -> int:
    counts = get_counts(puzzle)
    return prod(list(counts)[:3])


def part_2(puzzle: str) -> int:
    counts = get_counts(puzzle)
    return prod(list(counts)[-3:])


# -- Tests


def get_example_input() -> str:
    return """57
57
55
57
76
78
57
45
43
78
43
76
43
78
57
45
57
76
43
43
76"""


def test_part_1() -> None:
    test_input = get_example_input()
    assert part_1(test_input) == 186276


def test_part_2() -> None:
    test_input = get_example_input()
    assert part_2(test_input) == 193050


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 39288496


@no_input_skip
def test_part_2_real() -> None:
    real_input = read_input(__file__)
    assert part_2(real_input) == 102181716


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
