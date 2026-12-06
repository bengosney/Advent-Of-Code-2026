from collections import defaultdict

import pytest

from utils import no_input_skip, read_input

Point = tuple[int, int]
Lights = dict[int, set[int]]


def parse(puzzle: str) -> Lights:
    lights = defaultdict(set)
    for line in puzzle.splitlines():
        id, others = line.split("-")
        id = int(id)
        others = [int(n) for n in others.split(",")]
        lights[id].update(others)
        for other in others:
            lights[other].add(id)
    return dict(lights)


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


ANCHORS: dict[int, Point] = {
    1: (47, 30),
    2: (29, 59),
    3: (56, 35),
}

Grid = dict[int, Point]


def fill(lights: Lights) -> Grid:
    corner = next(id for id, others in lights.items() if len(others) == 2)
    grid: Grid = {corner: (0, 0)}
    at: dict[Point, int] = {(0, 0): corner}

    def place(id: int, position: Point) -> None:
        grid[id] = position
        at[position] = id

    x, current = 0, corner
    while not (x > 0 and len(lights[current]) == 2):
        current = next(o for o in lights[current] if o not in grid and len(lights[o]) < 4)
        x += 1
        place(current, (x, 0))
    width = x + 1

    y = 1
    while any(o not in grid for o in lights[at[(0, y - 1)]]):
        for x in range(width):
            (below,) = [o for o in lights[at[(x, y - 1)]] if o not in grid]
            place(below, (x, y))
        y += 1

    return grid


ORIENTATIONS = [
    lambda x, y: (x, y),
    lambda x, y: (-y, x),
    lambda x, y: (-x, -y),
    lambda x, y: (y, -x),
    lambda x, y: (-x, y),
    lambda x, y: (x, -y),
    lambda x, y: (y, x),
    lambda x, y: (-y, -x),
]


def part_2(puzzle: str, anchors: dict[int, Point] = ANCHORS, target: int = 2026) -> Point:
    lights = parse(puzzle)
    grid = fill(lights)

    for orient in ORIENTATIONS:
        ox, oy = orient(*grid[1])
        dx, dy = anchors[1][0] - ox, anchors[1][1] - oy

        def place(id: int) -> Point:
            x, y = orient(*grid[id])
            return x + dx, y + dy

        if all(place(id) == anchors[id] for id in anchors):
            return place(target)

    raise Exception("No orientation fits the anchors")  # noqa: TRY002, TRY003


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
