import pytest

from utils import no_input_skip, read_input


def count_instructions(barcode: str) -> int:
    instructions = 1
    for i in range(len(barcode) - 1):
        if barcode[i] != barcode[1 + 1]:
            instructions += 1
    return instructions


def shortest_repeat(line: str) -> int:
    for i in range(1, len(line) + 1):
        chunks = list(chunk_string(line, i))
        mapped = [[chunk[i] for chunk in chunks if i < len(chunk)] for i in range(max(map(len, chunks)))]
        for m in mapped:
            if len(set(m) - set("?")) > 1:
                break
        else:
            return i
    return len(line)


def chunk_string(line, n):
    for i in range(0, len(line), n):
        yield list(line[i : i + n])


def part_1(puzzle: str) -> int:
    instructions = 0
    for line in puzzle.splitlines():
        instructions += shortest_repeat(line)

    return instructions


def part_2(puzzle: str) -> int:
    pass


# -- Tests


EXAMPLES_PART_1 = [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1),
    ("rgbrgbrgbr\n?rv\no??v???y\n??bg?v??\n??b?????\n???", 16),
]


@pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_1)
def test_part_1(puzzle, expected) -> None:
    assert part_1(puzzle) == expected


def test_shortest_repeat():
    assert shortest_repeat("rgbrg") == 3


# EXAMPLES_PART_2 = [
#     ("", None),
# ]


# @pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_2)
# def test_part_2(puzzle, expected) -> None:
#     assert part_2(puzzle) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 8019


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
