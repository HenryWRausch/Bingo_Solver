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

LAYOUT: list[list[int]] = [[row * 5 + col for col in range(5)] for row in range(5)]
OTHER_LAYOUT: list[list[int]] = [list(reversed(row)) for row in LAYOUT]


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


def make_board(
    layout: list[list[int]] | None = None,
    extra_marks: list[tuple[int, int]] | None = None,
) -> BingoBoard:
    board = BingoBoard()
    if layout is not None:
        board.board = [row.copy() for row in layout]
        board.has_board = True
    if extra_marks is not None:
        board.marked_squares.update(extra_marks)
    return board


@pytest.mark.parametrize(
    "left, right, expected",
    [
        pytest.param(make_board(), make_board(), True, id="no-layouts-same-marks"),
        pytest.param(
            make_board(),
            make_board(extra_marks=[(0, 0)]),
            False,
            id="no-layouts-different-marks",
        ),
        pytest.param(
            make_board(LAYOUT), make_board(LAYOUT), True, id="same-layout-same-marks"
        ),
        pytest.param(
            make_board(LAYOUT), make_board(OTHER_LAYOUT), False, id="different-layout"
        ),
        pytest.param(
            make_board(LAYOUT),
            make_board(LAYOUT, [(0, 0)]),
            False,
            id="different-marks",
        ),
        pytest.param(make_board(LAYOUT), make_board(), False, id="only-one-has-layout"),
    ],
)
def test_eq(left: BingoBoard, right: BingoBoard, expected: bool):
    # Check both directions so equality stays symmetric
    assert (left == right) is expected
    assert (right == left) is expected


def test_eq_with_other_type():
    board = make_board()
    assert board.__eq__("not a board") is NotImplemented
    assert board != "not a board"
