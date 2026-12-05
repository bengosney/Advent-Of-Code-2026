# Standard Library
import re
from dataclasses import dataclass, field

import pytest


class NoMatchError(LookupError):
    def __init__(self, string: str) -> None:
        super().__init__(f"{string!r} has not matched a pattern")


@dataclass
class RegexIn:
    """Wrap a string so `match` statements can use regex patterns as cases.

    Comparing against a pattern (a `str` or compiled `re.Pattern`) does a full match
    and stores it, so groups can be read back with indexing.
    """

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


def test_regex_in_matches_string_pattern() -> None:
    assert RegexIn("123") == r"\d+"


def test_regex_in_matches_compiled_pattern() -> None:
    assert RegexIn("abc") == re.compile(r"[a-c]+")


def test_regex_in_match_statement() -> None:
    def classify(s: str) -> str:
        match RegexIn(s):
            case r"\d+" as d:
                return f"digit {d[0]}"
            case r"\*(\d+)" as d:
                return f"mul {d[1]}"
            case _:
                return "other"

    assert classify("42") == "digit 42"
    assert classify("*9") == "mul 9"
    assert classify("oct") == "other"


def test_regex_in_failed_match_clears_previous() -> None:
    r = RegexIn("abc")
    assert r == r"abc"
    assert r != r"\d+"
    with pytest.raises(NoMatchError):
        r[0]


def test_regex_in_getitem_before_match() -> None:
    with pytest.raises(NoMatchError, match="'abc' has not matched a pattern"):
        RegexIn("abc")[0]


def test_regex_in_unsupported_comparison() -> None:
    assert RegexIn("5") != 5
    assert RegexIn("5") != None  # noqa: E711


def test_regex_in_repr() -> None:
    r = RegexIn("abc")
    assert r == r"abc"
    assert repr(r) == "RegexIn(string='abc')"
