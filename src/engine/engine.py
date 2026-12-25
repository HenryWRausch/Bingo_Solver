"""Engine to run one bingo game of N players"""

from random import sample, shuffle


class Pattern:
    """Pattern for checking whether someone has bingo"""

    def __init__(self) -> None:
        # I'm sure there's some bitmasking to be done here but this works for now
        self.pattern: set[tuple[int, int]] = set()  # set of expected squares


class PatternSet:
    """A collection of multiple Patterns in one object"""

    def __init__(self) -> None:
        self.patterns: list[Pattern] = [Pattern()]

    def add_pattern(self, pattern: Pattern):
        self.patterns.append(pattern)


class BingoBoard:
    def __init__(
        self,
    ):
        self.has_board = False  # Make sure we don't do anything expecting a board before either assigning or generating a board

        # Which squares are marked (row, col)
        self.marked_squares = {(2, 2)}

    def __eq__(self, other: object):
        if not isinstance(other, BingoBoard):
            return NotImplemented

        if self.has_board and other.has_board:
            return (
                self.marked_squares == other.marked_squares
                and self.board == other.board
            )

        if self.has_board != other.has_board:
            return False

        if self.marked_squares != other.marked_squares:
            return False

        return not self.has_board or self.board == other.board

    def gen_rand_board(self) -> None:
        """Generate a legal board randomly"""

        # Create bags to pull balls from
        bags = [list(range(i, i + 15)) for i in range(1, 76, 15)]
        # this is a list because choice needs to be able to call by index

        # Create a dummy board to house future values
        self.board = [[-1 for _ in range(5)] for _ in range(5)]

        # Generate each column
        for col in range(5):
            nums = sample(bags[col], k=5)
            for row, n in enumerate(nums):
                self.board[row][col] = n

        # Set Free Square
        self.board[2][2] = -1

        # Create map for fast checks on markers
        self.square_map: dict[int, tuple[int, int]] = {}
        for i in range(5):
            for j in range(5):
                self.square_map[self.board[i][j]] = (i, j)

        self.has_board = True  # Flag that we now have a board

    def check_bingo(self, check: Pattern | PatternSet) -> bool:
        # Check for a winning board
        patterns = [check] if isinstance(check, Pattern) else check.patterns
        return any(p.pattern <= self.marked_squares for p in patterns)

    def mark_by_num(self, num: int):
        """Mark the square associated with a called number"""
        if not self.has_board:
            raise RuntimeError(
                "Board must be created before marking by called number",
            )

        pos = self.square_map.get(num)
        if pos is not None:
            self.marked_squares.add(pos)

    def clear_markers(self):
        """Remove all marked squares beside free space"""
        self.marked_squares = {(2, 2)}

    def print_board(self, markers: bool = True):
        """Print board neatly, defaulting to placing an XX in marked squares"""

        width = 5 * len(self.board[0]) + 1

        # print the top bar
        print("-" * width)

        for row in self.board:
            block = "|"  # leading pipe
            for val in row:
                if markers and self.square_map[val] in self.marked_squares:
                    square_str = "XX"
                elif val == -1:
                    square_str = "FS"
                else:
                    square_str = f"{val:02}"
                block += f" {square_str} |"
            print(block)
            print("-" * width)


class BingoEngine:
    def __init__(self, n_players: int, win_check: PatternSet | Pattern) -> None:
        self.player_count = n_players
        self.win_check = win_check

    def sim_game(self):
        """Play a game of bingo and return the winning player index (or indices) and the number of turns"""
        boards: list[BingoBoard] = []

        for _ in range(self.player_count):
            b = BingoBoard()
            b.gen_rand_board()
            boards.append(b)

        turn_count = 0
        balls = list(range(1, 76))
        shuffle(balls)

        while True:
            turn_count += 1
            ball = balls.pop()  # current ball
            winners: list[int] = []
            for player_num, board in enumerate(boards):
                board.mark_by_num(ball)
                if board.check_bingo(self.win_check):
                    winners.append(player_num)
            if winners:
                return (turn_count, winners)
