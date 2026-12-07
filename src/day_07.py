import pytest

from utils import no_input_skip, read_input

Point = tuple[int, int]


def parse_pos(pos: str) -> Point:
    x, y = pos.split(",")
    return int(x), int(y)


def add_points(a: Point, b: Point) -> Point:
    ax, ay = a
    bx, by = b
    return ax + bx, ay + by


def between_points(a: Point, b: Point) -> Point:
    ax, ay = a
    bx, by = b

    return (ax + bx) // 2, (ay + by) // 2


def parse(puzzle: str) -> dict[str, Point]:
    positions: dict[str, Point] = {}
    offsets: list[tuple[str, Point, str]] = []
    midpoints: list[tuple[str, str, str]] = []
    for line in puzzle.splitlines():
        parts = line.split(" ")
        match parts:
            case [var, "is", "at", pos]:
                positions[var] = parse_pos(pos)
            case [var, "is", pos, "from", other]:
                offsets.append((var, parse_pos(pos), other))
            case [var, "is", "between", a, "and", b]:
                midpoints.append((var, a, b))
            case _:
                raise Exception(f"Unknow: {line}")  # noqa: TRY002, TRY003

    progress = True
    while (offsets or midpoints) and progress:
        progress = False
        for item in offsets[:]:
            var, pos, other = item
            try:
                positions[var] = add_points(pos, positions[other])
                offsets.remove(item)
                progress = True
            except KeyError:
                pass

        for item in midpoints[:]:
            var, a, b = item
            try:
                positions[var] = between_points(positions[a], positions[b])
                midpoints.remove(item)
                progress = True
            except KeyError:
                pass

    return positions


def part_1(puzzle: str) -> Point:
    positions = parse(puzzle)
    return positions["SHOVEL"]


def part_2(puzzle: str) -> int:
    pass


# -- Tests


EXAMPLES_PART_1 = [
    (
        """A is at 10606,13707
B is +17,-161 from A
C is -91,+60 from D
E is at 10379,13888
G is +0,-0 from H
SHOVEL is between F and C
F is at 9960,13817
D is between E and B""",
        (10185, 13797),
    ),
]


@pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_1)
def test_part_1(puzzle, expected) -> None:
    assert part_1(puzzle) == expected


# EXAMPLES_PART_2 = [
#     ("", None),
# ]


# @pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_2)
# def test_part_2(puzzle, expected) -> None:
#     assert part_2(puzzle) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == (10044, 11358)


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
