import pytest

from utils import no_input_skip, read_input  # noqa: F401

def parse(puzzle: str) -> tuple[str, str, str]:
    lines = puzzle.splitlines()
    res = []
    for line in lines:
        _, value = line.split(":")
        res.append(value.strip())

    return tuple(res)
        

def part_1(puzzle: str) -> str:
    seed, start, length = parse(puzzle)

    password = seed
    start, length = int(start), int(length)
    target = start + length
    i = 1
    while len(password) < target:
        password += password[i - 1 : i - 1 + i][::-1]
        i += 1

    return password[start - 1:start - 1 + length]



def part_2(puzzle: str) -> int:
    pass


# -- Tests


EXAMPLES_PART_1 = [
    ("Seed: abcde\nPassword start: 60\nPassword length: 8", "dceacbed"),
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
    assert part_1(real_input) == "ngtrwmtgjwmkktrw"


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
