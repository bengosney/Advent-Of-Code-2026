# Standard Library
from pathlib import Path

INPUTS = Path(__file__).parents[2] / "inputs"


def read_input(day: str) -> str:
    """Read the input for a day, given its name (`day_01`) or solution file path (`__file__`)."""
    return (INPUTS / f"{Path(day).stem}.txt").read_text().rstrip()


ALPHABET = {
    ".##.\n#..#\n#..#\n####\n#..#\n#..#": "A",
    "###.\n#..#\n###.\n#..#\n#..#\n###.": "B",
    ".##.\n#..#\n#...\n#...\n#..#\n.##.": "C",
    "####\n#...\n###.\n#...\n#...\n####": "E",
    "####\n#...\n###.\n#...\n#...\n#...": "F",
    ".##.\n#..#\n#...\n#.##\n#..#\n.###": "G",
    "#..#\n#..#\n####\n#..#\n#..#\n#..#": "H",
    ".###\n..#.\n..#.\n..#.\n..#.\n.###": "I",
    "..##\n...#\n...#\n...#\n#..#\n.##.": "J",
    "#..#\n#.#.\n##..\n#.#.\n#.#.\n#..#": "K",
    "#...\n#...\n#...\n#...\n#...\n####": "L",
    ".##.\n#..#\n#..#\n#..#\n#..#\n.##.": "O",
    "###.\n#..#\n#..#\n###.\n#...\n#...": "P",
    "###.\n#..#\n#..#\n###.\n#.#.\n#..#": "R",
    ".###\n#...\n#...\n.##.\n...#\n###.": "S",
    "#..#\n#..#\n#..#\n#..#\n#..#\n.##.": "U",
    "#...\n#...\n.#.#\n..#.\n..#.\n..#.": "Y",
    "####\n...#\n..#.\n.#..\n#...\n####": "Z",
    "....\n....\n....\n....\n....\n....": "",
    "####\n#...\n#...\n#...\n####\n....": "TEST",
}


def ocr(input: dict[tuple[int, int], str]) -> str:
    all_x, _ = zip(*input)
    chars: str = ""
    char_count = max(all_x) // 4
    for i in range(char_count + 1):
        char: str = ""
        for y in range(6):
            for x in range(4):
                char += input[(x + (i * 5), y)]
            char += "\n"
        chars += ALPHABET[char.strip()]

    return chars.strip()


# --- tests


def test_read_input():
    assert read_input("day_00.py") == "123\n456\n012"


def test_ocr_letters():
    for chars, letter in ALPHABET.items():
        grid: dict[tuple[int, int], str] = {}
        for y, line in enumerate(chars.split("\n")):
            for x, cell in enumerate(line):
                grid[(x, y)] = cell
        assert ocr(grid) == letter
