from collections import defaultdict

import pytest

from utils import no_input_skip, read_input


def parse_grid(puzzle: str) -> tuple[defaultdict[tuple[int, int], str], int, int]:
    forest = defaultdict(lambda: ".")
    max_x = 0
    max_y = 0
    for y, line in enumerate(puzzle.splitlines()):
        for x, c in enumerate(line):
            forest[(x, y)] = c
            max_y = max(max_y, y)
        max_x = max(max_x, x)

    return forest, max_x, max_y


def part_1(puzzle: str) -> int:
    forest, max_x, max_y = parse_grid(puzzle)
    squares = 0
    for x in range(max_x):
        for y in range(max_y):
            if forest[(x, y)] == "#":
                for i in range(1, max_x + 1):
                    if forest[(x + i, y)] == "#" and forest[(x, y + i)] == "#" and forest[(x + i, y + i)] == "#":
                        squares += 1

    return squares


def part_2(puzzle: str) -> int:
    forest, max_x, max_y = parse_grid(puzzle)
    squares = 0
    for y in range(max_y):
        for x in range(max_x):
            if forest[(x, y)] == "#":
                for i in range(1, max_x + 1):
                    for j in range(i):
                        b = (x + (i - j), y + j)
                        c = (x - j, y + (i - j))
                        d = (x + (i - (j * 2)), y + i)
                        if forest[b] == "#" and forest[c] == "#" and forest[d] == "#":
                            squares += 1

    return squares


# -- Tests

EXAMPLES_PART_1 = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#..#\n.....\n.....\n.#..#\n.....", 1),
    (".....\n.....\n.##..\n.##..\n.....", 1),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 1),
    ("#..#\n.##.\n.##.\n#..#", 2),
    ("#...#\n.....\n..#.#\n.....\n#.#.#", 2),
    ("#...#..\n.......\n..#...#\n.......\n#...#..\n.......\n..#...#", 2),
    (".##..\n.##.#\n.....\n#.##.\n..##.", 2),
    ("#.#.#\n.....\n#.#.#\n.....\n#.#.#", 5),
    ("#####\n#####\n#####\n#####\n#####", 30),
]


@pytest.mark.parametrize("forest, expected", EXAMPLES_PART_1)
def test_part_1(forest, expected) -> None:
    assert part_1(forest) == expected


EXAMPLES_PART_2 = [
    ("#...#\n.....\n.....\n.....\n#...#", 1),
    (".#...\n....#\n.....\n#....\n...#.", 1),
    ("..#..\n.....\n#...#\n.....\n..#..", 1),
    ("....#..\n.......\n#......\n.......\n......#\n.......\n..#....", 1),
    ("#..#..#\n.......\n.......\n#..#..#\n.......\n.......\n#..#..#", 6),
    ("..#....\n....#..\n.#....#\n...#...\n#....#.\n..#....\n....#..", 6),
    ("#.###\n.##.#\n##.##\n.#.#.\n.##.#", 5),
    ("#######\n#######\n#######\n#######\n#######\n#######\n#######", 196),
]


@pytest.mark.parametrize("forest, expected", EXAMPLES_PART_2)
def test_part_2(forest, expected) -> None:
    assert part_2(forest) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 380


@no_input_skip
def test_part_2_real() -> None:
    real_input = read_input(__file__)
    assert part_2(real_input) == 1980


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
