"""
Game is the coordinator described in Design.md/Architecture.md: it owns
a Board and the current Piece (composition), and exposes a small set of
verbs (move_left, move_right, soft_drop, hard_drop, rotate_current_piece)
that UIMenu/main.py call in response to input. Nothing outside Game
needs to know how movement, locking, or line-clearing actually work -
that's the abstraction boundary.

Like Board and Piece, Game has no pygame dependency, so all of this
can be unit tested with no display attached.

Refactoring todo:
- Inputs call this and game decides what to do. 
    - Games doesn't need to know about input
    - Example: Input recieves a left press then call Game handle left input

"""

import random

from elements.gameLogic.board import Board
from elements.gameLogic.piece import Piece, PIECE_SHAPES
from elements.missionData.mission_data import MISSION_BOARDS, MISSION_GOAL_ROW


class Game:
    PIECE_CLASS = Piece
    PIECE_SHAPES = PIECE_SHAPES

    # Points for clearing lines are multiplied by this. Harder modes
    # (see NewPieceGame) override it with a bigger number.
    SCORE_MULTIPLIER = 1

    # Where the high score is kept between sessions, relative to the
    # folder the game is run from.
    HIGH_SCORE_FILE = "score.txt"

    def __init__(self, height, width):
        """
        Matches the original's actual startup behavior: the global
        State started as "gameover" and initialize()/make_figure() were
        never called before the loop began (they were commented out).
        So the game boots straight to the game-over/mode-select screen,
        with no board or piece yet - not into "start".
        """
        self.height = height
        self.width = width
        self.score = 0
        self.high_score = self._load_high_score()
        self.state = "gameover"
        self.is_mission = False
        self.mission_board = 0
        self.board = None
        self.current_piece = None
        self.PIECE_SHAPES = type(self).PIECE_SHAPES
        
        # Start next piece
        piece_type = random.randint(0, len(self.PIECE_SHAPES) - 1)
        self.next_piece = self.PIECE_CLASS(piece_type, x=3, y=0)

    def reset(self, height, width, is_mission=False, mission_board=0):
        """
        Starts a fresh round. Deliberately keeps high_score across
        resets, matching the original game's behavior (HighScore
        persisted across restarts, only Score reset to 0).

        `mission_board` indexes MISSION_BOARDS and is only used when
        `is_mission` is True. Out-of-range values wrap around.
        """
        self.height = height
        self.width = width
        self.is_mission = is_mission
        self.mission_board = mission_board % len(MISSION_BOARDS)
        initial_grid = MISSION_BOARDS[self.mission_board] if is_mission else None
        self.board = Board(height, width, initial_grid)
        self.score = 0
        self.state = "start"
        self.spawn_piece()

    @property
    def goal_row(self):
        """The row a mission must clear to finish, or None in endless mode."""
        return MISSION_GOAL_ROW if self.is_mission else None

    def spawn_piece(self):
        self.current_piece = self.next_piece
        piece_type = random.randint(0, len(self.PIECE_SHAPES) - 1)
        self.next_piece = self.PIECE_CLASS(piece_type, x=3, y=0)

    def move_left(self):
        self._try_move(-1, 0)

    def move_right(self):
        self._try_move(1, 0)

    def _try_move(self, dx, dy):
        assert self.board is not None and self.current_piece is not None, \
            "_try_move() called before the game has started"
        self.current_piece.move(dx, dy)
        if self.board.intersects(self.current_piece):
            self.current_piece.move(-dx, -dy)  # revert

    def rotate_current_piece(self):
        assert self.board is not None and self.current_piece is not None, \
            "rotate_current_piece() called before the game has started"
        old_rotation = self.current_piece.rotation
        self.current_piece.rotate()
        if self.board.intersects(self.current_piece):
            self.current_piece.rotation = old_rotation  # revert

    def soft_drop(self):
        """Move the current piece down one row, locking it if it can't."""
        assert self.board is not None and self.current_piece is not None, \
            "soft_drop() called before the game has started"
        self.current_piece.move(0, 1)
        if self.board.intersects(self.current_piece):
            self.current_piece.move(0, -1)
            self._lock_and_advance()

    def hard_drop(self):
        """Drop the current piece straight to the floor and lock it."""
        assert self.board is not None and self.current_piece is not None, \
            "hard_drop() called before the game has started"
        while not self.board.intersects(self.current_piece):
            self.current_piece.move(0, 1)
        self.current_piece.move(0, -1)
        self._lock_and_advance()

    def _lock_and_advance(self):
        assert self.board is not None and self.current_piece is not None, \
            "_lock_and_advance() called before the game has started"
        self.board.lock_piece(self.current_piece)
        lines_cleared = self.board.clear_full_lines()
        self.score += lines_cleared ** 2 * self.SCORE_MULTIPLIER

        if self.high_score < self.score:
            self.high_score = self.score

        self.spawn_piece()
        if self.board.intersects(self.current_piece):
            self._save_high_score()
            self.state = "gameover"

        if self.is_mission and self.board.is_row_empty(self.goal_row):
            self._save_high_score()
            self.state = "gameover"

    def _save_high_score(self):
        with open(self.HIGH_SCORE_FILE, "w") as file:
            file.write(str(self.high_score))

    def _load_high_score(self):
        """
        The high score saved by an earlier session, or 0 if there isn't
        one yet (first launch) or the file can't be read as a number.
        """
        try:
            with open(self.HIGH_SCORE_FILE) as file:
                return max(int(file.read().strip()), 0)
        except (OSError, ValueError):
            return 0
