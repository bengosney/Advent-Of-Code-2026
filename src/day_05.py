from collections import deque
from collections.abc import Callable
from itertools import product

import pytest

from utils import no_input_skip, read_input


def make_button(button: str) -> Callable[[int], int]:
    match list(button):
        case [d]:
            n = int(d)
            return lambda display: display * 10 + n
        case ["*", d]:
            n = int(d)
            return lambda display: display * n
        case ["/", d]:
            n = int(d)
            return lambda display: display // n
        case [d1, "-", ">", d2]:
            return lambda display: int(str(display).replace(d1, d2))
        case ["o", "c", "t"]:
            return lambda display: int(f"{display:o}")
        case ["b", "k", "s", "p"]:
            return lambda display: display // 10
    raise ValueError(f"Unknown button: {button!r}")  # noqa: TRY003


def part_1(puzzle: str) -> int:
    buttons = [make_button(b) for b in f"{puzzle}".replace("[", "").replace("]", "").split(" ")]
    results = set()
    for i in range(1, 4):
        for combo in product(buttons, repeat=i):
            display = 0
            for button in combo:
                display = button(display)
            results.add(display)

    return sum(results)


def part_2(puzzle: str) -> int:
    buttons = [make_button(b) for b in f"{puzzle}".replace("[", "").replace("]", "").split(" ")]
    seen = {0}
    queue = deque([0])
    while queue:
        display = queue.popleft()
        for button in buttons:
            new = button(display)
            if new <= 9999 and new not in seen:
                seen.add(new)
                queue.append(new)
    return sum(seen)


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
    display = 0
    for button in buttons:
        display = make_button(button)(display)
    assert display == result


EXAMPLES_PART_2 = [
    ("[9] [*9] [/2] [1->9] [oct] [bksp]", 35332647),
]


@pytest.mark.parametrize("puzzle, expected", EXAMPLES_PART_2)
def test_part_2(puzzle, expected) -> None:
    assert part_2(puzzle) == expected


@no_input_skip
def test_part_1_real() -> None:
    real_input = read_input(__file__)
    assert part_1(real_input) == 22118


@no_input_skip
def test_part_2_real() -> None:
    real_input = read_input(__file__)
    assert part_2(real_input) == 43595896


# -- Main

if __name__ == "__main__":
    real_input = read_input(__file__)

    print(f"Part1: {part_1(real_input)}")
    print(f"Part2: {part_2(real_input)}")
