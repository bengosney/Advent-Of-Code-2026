import pytest

from utils import no_input_skip, read_input


def parse_grid(puzzle: str) -> set[tuple[int, int]]:
    forest = set()
    for y, line in enumerate(puzzle.splitlines()):
        for x, c in enumerate(line):
            if c == "#":
                forest.add((x, y))

    return forest


def part_1(puzzle: str) -> int:
    forest = parse_grid(puzzle)
    max_x = max(x for x, _ in forest)
    squares = 0
    for x, y in forest:
        for i in range(1, max_x + 1):
            if (x + i, y) in forest and (x, y + i) in forest and (x + i, y + i) in forest:
                squares += 1

    return squares


def part_2(puzzle: str) -> int:
    forest = parse_grid(puzzle)
    trees = sorted(forest, key=lambda p: (p[1], p[0]))
    squares = 0

    for ax, ay in forest:
        for bx, by in trees:
            dx, dy = bx - ax, by - ay
            if dy > ax:
                break
            if dx > 0 and dy >= 0:
                if (ax - dy, ay + dx) in forest and (bx - dy, by + dx) in forest:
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
