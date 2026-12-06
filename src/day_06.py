from collections import defaultdict

import pytest

from utils import no_input_skip, read_input


def parse(puzzle: str) -> defaultdict[int, set[int]]:
    lights = defaultdict(set)
    for line in puzzle.splitlines():
        id, others = line.split("-")
        id = int(id)
        others = [int(n) for n in others.split(",")]
        lights[id].update(others)
        for other in others:
            lights[other].add(id)
    return lights


def part_1(puzzle: str) -> int:
    lights = parse(puzzle)
    ids = set(lights.keys())
    outter = set()
    for id in ids:
        if len(lights[id]) < 4:
            outter.add(id)
    inner = ids - outter

    while len(inner) > 1:
        next_outter = set()
        for id in inner:
            if any(i in outter for i in lights[id]):
                next_outter.add(id)
        outter.update(next_outter)
        inner = ids - outter

    return inner.pop()


ANCHORS: dict[int, tuple[int, int]] = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}


def part_2(puzzle: str, anchors: dict[int, tuple[int, int]] = ANCHORS, target: int = 2026) -> tuple[int, int]:
    pass


# -- Tests


EXAMPLES_PART_1 = [
    ("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3", 6),
]


@pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_1)
def test_part_1(puzzle, expected) -> None:
    assert part_1(puzzle) == expected


EXAMPLES_PART_2 = [
    ("7-8\n6-9,8\n1-4,6\n5-7,6,2\n9-2,4\n3-1\n8-3", {1: (11, 20), 2: (10, 22), 3: (12, 20)}, 7, (12, 22)),
]


@pytest.mark.parametrize("puzzle, anchors, target, expected", EXAMPLES_PART_2)
def test_part_2(puzzle, anchors, target, expected) -> None:
    assert part_2(puzzle, anchors, target) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 535


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
