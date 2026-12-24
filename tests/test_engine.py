import pytest

from src.engine.engine import BingoBoard
from src.engine.patterns import FiveAnyWay, TopRow

ROWS = [{(r, c) for c in range(5)} for r in range(5)]
COLUMNS = [{(r, c) for r in range(5)} for c in range(5)]
DIAGONALS = [
    {(i, i) for i in range(5)},
    {(i, 4 - i) for i in range(5)},
]
ALL_LINES = ROWS + COLUMNS + DIAGONALS


def make_card(marked: set[tuple[int, int]]) -> BingoBoard:
    card = BingoBoard()
    card.marked_squares = set(marked)  # overrides anything set by __init__
    return card


@pytest.mark.parametrize("line", ALL_LINES)
def test_every_line_wins(line: set[tuple[int, int]]):
    assert make_card(line).check_bingo(FiveAnyWay())


@pytest.mark.parametrize("line", ALL_LINES)
def test_four_of_five_does_not_win(line: set[tuple[int, int]]):
    incomplete = set(sorted(line)[:-1])
    assert not make_card(incomplete).check_bingo(FiveAnyWay())


def test_empty_card_does_not_win():
    assert not make_card(set()).check_bingo(FiveAnyWay())


def test_extra_marks_still_win():
    assert make_card(ROWS[0] | {(3, 3)}).check_bingo(FiveAnyWay())


def test_single_pattern_argument():
    assert make_card(ROWS[0]).check_bingo(TopRow())
    assert not make_card(ROWS[1]).check_bingo(TopRow())
