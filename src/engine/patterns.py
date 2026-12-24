"""Patterns for winning boards"""

from .engine import Pattern, PatternSet


class FiveAnyWay(PatternSet):
    """Five in a row any way"""

    def __init__(self) -> None:
        self.patterns = [
            TopRow(),
            SecondRow(),
            MiddleRow(),
            FourthRow(),
            BottomRow(),
            FirstColumn(),
            SecondColumn(),
            MiddleColumn(),
            FourthColumn(),
            LastColumn(),
            MainDiagonal(),
            AntiDiagonal(),
        ]


class TopRow(Pattern):
    """The top row"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 0), (0, 1), (0, 2), (0, 3), (0, 4)}


class SecondRow(Pattern):
    """The second row"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(1, 0), (1, 1), (1, 2), (1, 3), (1, 4)}


class MiddleRow(Pattern):
    """The middle row"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(2, 0), (2, 1), (2, 2), (2, 3), (2, 4)}


class FourthRow(Pattern):
    """The fourth row"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(3, 0), (3, 1), (3, 2), (3, 3), (3, 4)}


class BottomRow(Pattern):
    """The bottom row"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(4, 0), (4, 1), (4, 2), (4, 3), (4, 4)}


class FirstColumn(Pattern):
    """The first column"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 0), (1, 0), (2, 0), (3, 0), (4, 0)}


class SecondColumn(Pattern):
    """The second column"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 1), (1, 1), (2, 1), (3, 1), (4, 1)}


class MiddleColumn(Pattern):
    """The middle column"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 2), (1, 2), (2, 2), (3, 2), (4, 2)}


class FourthColumn(Pattern):
    """The fourth column"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 3), (1, 3), (2, 3), (3, 3), (4, 3)}


class LastColumn(Pattern):
    """The last column"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 4), (1, 4), (2, 4), (3, 4), (4, 4)}


class MainDiagonal(Pattern):
    """Top left to bottom right"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 0), (1, 1), (2, 2), (3, 3), (4, 4)}


class AntiDiagonal(Pattern):
    """Top right to bottom left"""

    def __init__(self) -> None:
        self.pattern: set[tuple[int, int]] = {(0, 4), (1, 3), (2, 2), (3, 1), (4, 0)}
