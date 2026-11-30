import contextlib
from collections.abc import Callable
from cProfile import Profile
from enum import StrEnum
from importlib import import_module
from pathlib import Path
from pstats import Stats
from statistics import mean
from time import perf_counter
from types import ModuleType
from typing import Any

import typer
from rich.console import Console
from rich.progress import Progress
from rich.table import Table

from utils import read_input

YEAR = 2026
SRC = Path(__file__).parent
DAYS = sorted(p.stem for p in SRC.glob("day_*.py"))

DayType = StrEnum("DayType", {day.upper(): day for day in DAYS})

app = typer.Typer()


class SortType(StrEnum):
    CALLS = "calls"
    CUMULATIVE = "cumulative"
    FILENAME = "filename"
    LINE = "line"
    NAME = "name"
    NFL = "nfl"
    PCALLS = "pcalls"
    STDNAME = "stdname"
    TIME = "time"


class PartType(StrEnum):
    PART_1 = "part_1"
    PART_2 = "part_2"


def run_part(module: ModuleType, part: int, puzzle: str) -> Any:
    with contextlib.suppress(Exception):
        return getattr(module, f"part_{part}")(puzzle)
    return None


def results_table(
    title: str,
    days: list[DayType],
    runs_per_part: int,
    cell: Callable[[ModuleType, int, str, Callable[[], None]], str],
) -> None:
    """Build a Day / Part 1 / Part 2 table, filling each part's cell with `cell`."""
    day_names = [d.value for d in days] or DAYS

    table = Table(title=title)
    table.add_column("Day", justify="center", style="bold")
    table.add_column("Part 1", justify="right")
    table.add_column("Part 2", justify="right")

    with Progress(transient=True) as progress:
        task = progress.add_task("Running code", total=len(day_names) * 2 * runs_per_part)

        def advance() -> None:
            progress.update(task, advance=1)

        for day in sorted(day_names):
            module, puzzle = import_module(day), read_input(day)
            table.add_row(str(int(day.removeprefix("day_"))), *(cell(module, part, puzzle, advance) for part in (1, 2)))

    Console().print(table)


@app.command()
def benchmark(iterations: int = 10, days: list[DayType] = []) -> None:
    def timed(module: ModuleType, part: int, puzzle: str, advance: Callable[[], None]) -> str:
        times = []
        for _ in range(iterations):
            start = perf_counter()
            run_part(module, part, puzzle)
            times.append(perf_counter() - start)
            advance()
        return f"{mean(times):.4f}s"

    results_table(f"Advent of Code {YEAR} - Timings\n({iterations:,} iterations)", days, iterations, timed)


@app.command()
def answers(days: list[DayType] = []) -> None:
    def answer(module: ModuleType, part: int, puzzle: str, advance: Callable[[], None]) -> str:
        result = run_part(module, part, puzzle)
        advance()
        return str(result)

    results_table(f"Advent of Code {YEAR} - Answers", days, 1, answer)


@app.command()
def profile(day: DayType, part: PartType, sort: SortType = SortType.CALLS) -> None:
    module, puzzle = import_module(day), read_input(day)

    with Profile() as profiler:
        getattr(module, part)(puzzle)
        Stats(profiler).strip_dirs().sort_stats(sort).print_stats()


if __name__ == "__main__":
    app()
