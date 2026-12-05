import re
from collections.abc import Iterable
from dataclasses import dataclass, field
from itertools import permutations

import pytest

from utils import no_input_skip, read_input


class NoMatchError(LookupError):
    def __init__(self, string: str) -> None:
        super().__init__(f"{string!r} has not matched a pattern")


@dataclass
class RegexIn:
    string: str
    match: re.Match[str] | None = field(default=None, compare=False, repr=False)

    def __eq__(self, other: object) -> bool:
        if isinstance(other, str):
            other = re.compile(other)
        if not isinstance(other, re.Pattern):
            return NotImplemented
        self.match = other.fullmatch(self.string)
        return self.match is not None

    def __getitem__(self, group: int | str) -> str:
        if self.match is None:
            raise NoMatchError(self.string)
        return self.match[group]

    def __hash__(self) -> int:
        return hash(self.string)


def run(buttons: Iterable[str]) -> int:
    display: int = 0
    for button in buttons:
        match RegexIn(button):
            case r"\d+" as d:
                if display == 0:
                    display = int(d[0])
                else:
                    display = int(f"{display}{d[0]}")
            case r"\*(\d+)" as d:
                display *= int(d[1])
            case r"\/(\d+)" as d:
                display = int(display / int(d[1]))
            case r"(\d+)->(\d+)" as d:
                display = int(str(display).replace(d[1], d[2]))
            case r"oct" as d:
                display = int(f"{display:o}")
            case r"bksp" as d:
                display = int(f"{display}"[:-1] or "0")

    return display


def part_1(puzzle: str) -> int:
    buttons = f"{puzzle} {puzzle} {puzzle}".replace("[", "").replace("]", "").split(" ")
    results = set()
    for i in range(1, 4):
        for combo in permutations(buttons, i):
            results.add(run(combo))

    return sum(results)


def part_2(puzzle: str) -> int:
    pass


# -- Tests


EXAMPLES_PART_1 = [
    ("[9] [*9] [/2] [1->9] [oct] [bksp]", 4268),
]


@pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_1)
def test_part_1(puzzle, expected) -> None:
    assert part_1(puzzle) == expected


EXAMPLE_BUTTONS = [
    (["9", "oct", "bksp"], 1),
    (["9", "/2", "/2"], 2),
    (["9", "/2"], 4),
    (["9", "oct", "/2"], 5),
    (["9", "*9", "bksp"], 8),
    (["9"], 9),
    (["9", "oct"], 11),
    (["9", "oct", "oct"], 13),
    (["9", "/2", "*9"], 36),
    (["9", "*9", "/2"], 40),
    (["9", "9", "/2"], 49),
    (["9", "*9"], 81),
    (["9", "*9", "1->9"], 89),
    (["9", "9"], 99),
    (["9", "oct", "9"], 119),
    (["9", "*9", "oct"], 121),
    (["9", "9", "oct"], 143),
    (["9", "*9", "*9"], 729),
    (["9", "*9", "9"], 819),
    (["9", "9", "*9"], 891),
    (["9", "9", "9"], 999),
]


@pytest.mark.parametrize("buttons, result", EXAMPLE_BUTTONS)
def test_buttons(buttons, result):
    assert run(buttons) == result


# EXAMPLES_PART_2 = [
#     ("", None),
# ]


# @pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_2)
# def test_part_2(puzzle, expected) -> None:
#     assert part_2(puzzle) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 22118


# @no_input_skip
# def test_part_2_real() -> None:
#     real_input = read_input(__file__)
#     assert part_2(real_input) is not None


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
