"""
Unit tests for game.py.

Game pulls in randomness (which piece type spawns next) via
random.randint(), so tests that need a predictable next piece pin it
with monkeypatch rather than looping until they get lucky. No pygame
dependency anywhere here - Game, Board, and Piece are pure logic.
"""

import random

import pytest

from elements.gameLogic.game import Game
from elements.gameLogic.piece import PIECE_SHAPES
from elements.missionData.mission_data import (
    HARD_MISSION_FIELD, MISSION_BOARDS, MISSION_FIELD, MISSION_GOAL_ROW, MISSIONS,
)
from grid_helpers import board_from_rows, grid_values, is_filled


def fixed_random(value):
    """Returns a stand-in for random.randint that always returns `value`."""
    return lambda a, b: value


# ---------------------------------------------------------------------
# startup / mode selection
# ---------------------------------------------------------------------

def test_game_boots_into_gameover_with_no_board_or_piece():
    """
    Matches the original's real behavior: on launch, State started as
    "gameover" and no board/piece existed yet, because initialize()
    was never called before the main loop began. This is what shows
    the "press S / M" mode-select screen on startup.
    """
    game = Game(20, 10)
    assert game.state == "gameover"
    assert game.board is None
    assert game.current_piece is None
    assert game.score == 0
    assert game.high_score == 0


def test_reset_starts_endless_mode_with_an_empty_board(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    assert game.state == "start"
    assert game.board is not None
    assert all(game.board.is_row_empty(row) for row in range(20))
    assert game.current_piece is not None


def test_reset_mission_mode_loads_the_mission_field(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True)
    assert game.state == "start"
    assert grid_values(game.board) == MISSION_FIELD
    # confirm it's a copy, not the same list, like test_board.py checks for Board directly
    assert game.board.grid is not MISSION_FIELD


def test_reset_resets_score_but_keeps_high_score(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.score = 10
    game.high_score = 10
    game.reset(20, 10, is_mission=False)
    assert game.score == 0
    assert game.high_score == 10  # NOT reset - matches original's HighScore persistence


# ---------------------------------------------------------------------
# spawn_piece()
# ---------------------------------------------------------------------

def test_spawn_piece_always_starts_at_x3_y0(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(2))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    assert game.current_piece.type == 2
    assert game.current_piece.x == 3
    assert game.current_piece.y == 0
    assert game.current_piece.rotation == 0


# ---------------------------------------------------------------------
# movement / rotation (delegates to Board.intersects, but confirms the
# "try then revert if blocked" behavior at the Game level)
# ---------------------------------------------------------------------

def test_move_left_and_right_when_space_is_clear(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))  # O-piece, simplest shape
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    start_x = game.current_piece.x
    game.move_right()
    assert game.current_piece.x == start_x + 1
    game.move_left()
    assert game.current_piece.x == start_x


def test_move_reverts_when_blocked_by_wall(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))  # Figures[6][0] == [1,2,5,6]
    game = Game(3, 4)
    game.reset(3, 4, is_mission=False)
    game.current_piece.x = 2  # columns 1,2 of the shape -> already at col 3, the max legal spot
    game.move_right()  # would push column 2+1=3 -> col 4 of a width-4 board (0..3) -> illegal
    assert game.current_piece.x == 2  # move was rejected


def test_rotate_current_piece_advances_rotation(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(3))  # type 3 has 4 rotation states
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.rotate_current_piece()
    assert game.current_piece.rotation == 1


def test_rotate_reverts_when_it_would_intersect(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(3))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.current_piece.x = -3  # jam it against the left wall
    game.rotate_current_piece()
    assert game.current_piece.rotation == 0  # rotation rejected


# ---------------------------------------------------------------------
# soft_drop() / hard_drop() / locking
# ---------------------------------------------------------------------

def test_soft_drop_moves_piece_down_by_one_when_space_is_clear(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.soft_drop()
    assert game.current_piece.y == 1


def test_soft_drop_locks_the_piece_when_it_reaches_the_floor(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))  # O-piece, 2 rows tall
    game = Game(2, 10)  # a 2-row board - the piece is already at the floor
    game.reset(2, 10, is_mission=False)
    game.soft_drop()
    # the piece should have locked into the board rather than falling further
    assert is_filled(game.board, 1, 4) and is_filled(game.board, 1, 5)


def test_hard_drop_drops_straight_to_the_floor_and_locks(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(5, 10)
    game.reset(5, 10, is_mission=False)
    game.hard_drop()
    # the O-piece's bottom row should have landed on the board's last row
    assert is_filled(game.board, 4, 4) and is_filled(game.board, 4, 5)


def test_locking_a_piece_scores_points_for_cleared_lines(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(3, 4)
    game.reset(3, 4, is_mission=False)
    # pre-fill the board so the O-piece's drop completes a full row
    game.board = board_from_rows([
        [0, 0, 0, 0],
        [0, 0, 0, 0],
        [7, 7, 0, 0],  # missing the two columns the piece will fill
    ])
    game.current_piece.x = 1
    game.current_piece.y = 1
    game.hard_drop()
    assert game.score == 1  # one line cleared -> 1**2 point


def test_locking_updates_high_score_only_when_beaten(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(3, 4)
    game.reset(3, 4, is_mission=False)
    game.high_score = 5
    game.board = board_from_rows([[0, 0, 0, 0], [0, 0, 0, 0], [7, 7, 0, 0]])
    game.current_piece.x = 1
    game.current_piece.y = 1
    game.hard_drop()
    assert game.score == 1
    assert game.high_score == 5  # unchanged, since 1 < 5


def test_locking_triggers_gameover_when_the_next_piece_has_no_room(monkeypatch):
    """
    Uses a board that's only 2 rows tall (but normal width, so the
    piece legitimately spawns in-bounds). The first O-piece fills the
    entire board; the second spawn - same shape, same spawn position -
    then has nowhere to go, which should flip state to "gameover".
    """
    monkeypatch.setattr(random, "randint", fixed_random(6))  # every spawn is type 6
    game = Game(2, 10)
    game.reset(2, 10, is_mission=False)
    game.hard_drop()  # first piece fills rows 0-1 at columns 4-5
    assert game.state == "gameover"


# ---------------------------------------------------------------------
# guard asserts: methods must not be called before the game has started
# ---------------------------------------------------------------------

@pytest.mark.parametrize("method_name", [
    "move_left", "move_right", "rotate_current_piece", "soft_drop", "hard_drop",
])
def test_gameplay_methods_assert_if_called_before_reset(method_name):
    game = Game(20, 10)  # boots into "gameover", no board/piece yet
    method = getattr(game, method_name)
    with pytest.raises(AssertionError):
        method()


def test_clearing_two_lines_scores_four_and_raises_high_score(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(4, 4)
    game.reset(4, 4, is_mission=False)
    game.board = board_from_rows([[0, 0, 0, 0], [0, 0, 0, 0], [7, 7, 0, 0], [7, 7, 0, 0]])
    game.current_piece.x = 1  # O-piece fills columns 2 and 3
    game.hard_drop()
    assert game.score == 4
    assert game.high_score == 4


def test_move_reverts_when_blocked_by_left_wall(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.current_piece.x = -1  # O-piece already against column 0
    game.move_left()
    assert game.current_piece.x == -1


def test_playing_mission_mode_never_changes_mission_field(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    snapshot = [row[:] for row in MISSION_FIELD]
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True)
    game.hard_drop()
    assert MISSION_FIELD == snapshot


# ---------------------------------------------------------------------
# mission boards
# ---------------------------------------------------------------------

@pytest.mark.parametrize("mission_board, layout", [
    (0, MISSION_FIELD),
    (1, HARD_MISSION_FIELD),
])
def test_reset_loads_the_chosen_mission_board(monkeypatch, mission_board, layout):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True, mission_board=mission_board)
    assert game.mission_board == mission_board
    assert grid_values(game.board) == layout


def test_mission_board_out_of_range_wraps_around(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True, mission_board=len(MISSION_BOARDS))
    assert game.mission_board == 0
    assert grid_values(game.board) == MISSION_FIELD


def test_endless_mode_ignores_the_mission_board(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False, mission_board=1)
    assert all(game.board.is_row_empty(row) for row in range(20))


def test_every_mission_board_fits_the_standard_board():
    for layout in MISSION_BOARDS:
        assert len(layout) == 20
        assert all(len(row) == 10 for row in layout)


def test_every_mission_board_starts_with_blocks_on_the_goal_row():
    """Otherwise the mission would end the moment the first piece lands."""
    for layout in MISSION_BOARDS:
        assert any(value != 0 for value in layout[MISSION_GOAL_ROW])


@pytest.mark.parametrize("is_mission, expected", [(True, MISSION_GOAL_ROW), (False, None)])
def test_goal_row_only_exists_in_mission_mode(monkeypatch, is_mission, expected):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=is_mission)
    assert game.goal_row == expected


def test_mission_ends_once_the_goal_row_is_cleared(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True)
    for cell in game.board.grid[MISSION_GOAL_ROW]:
        cell.clear()
    game.hard_drop()  # any lock checks the goal row
    assert game.state == "gameover"


def test_mission_keeps_going_while_the_goal_row_has_blocks(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True)
    game.hard_drop()
    assert game.state == "start"


def test_endless_mode_does_not_end_when_the_goal_row_is_empty(monkeypatch):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.hard_drop()
    assert game.board.is_row_empty(MISSION_GOAL_ROW)
    assert game.state == "start"


# ---------------------------------------------------------------------
# high score file (tests run in a temp folder - see conftest.py)
# ---------------------------------------------------------------------

def test_game_over_saves_the_high_score_to_score_txt(monkeypatch, tmp_path):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(2, 10)
    game.reset(2, 10, is_mission=False)
    game.high_score = 7
    game.hard_drop()  # fills the 2-row board -> game over
    assert game.state == "gameover"
    assert (tmp_path / "score.txt").read_text() == "7"


def test_no_score_file_is_written_while_still_playing(monkeypatch, tmp_path):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(20, 10)
    game.reset(20, 10, is_mission=False)
    game.hard_drop()
    assert not (tmp_path / "score.txt").exists()


# ---------------------------------------------------------------------
# every mission layout is playable
# ---------------------------------------------------------------------

@pytest.mark.parametrize("mission", MISSIONS, ids=lambda mission: mission.name)
def test_mission_has_no_full_rows_to_start(mission):
    """A full row would clear itself as soon as the first piece lands."""
    assert all(0 in row for row in mission.layout)


@pytest.mark.parametrize("mission", MISSIONS, ids=lambda mission: mission.name)
def test_mission_leaves_room_to_spawn_pieces(mission):
    assert all(value == 0 for row in mission.layout[:4] for value in row)


@pytest.mark.parametrize("mission", MISSIONS, ids=lambda mission: mission.name)
def test_mission_uses_real_tile_colors(mission):
    """0 is empty; 1-7 are the normal piece colors."""
    assert all(0 <= value <= 7 for row in mission.layout for value in row)


def test_missions_have_unique_names_and_layouts():
    assert len({mission.name for mission in MISSIONS}) == len(MISSIONS)
    assert len({id(mission.layout) for mission in MISSIONS}) == len(MISSIONS)


def test_mission_boards_match_missions_in_order():
    assert MISSION_BOARDS == tuple(mission.layout for mission in MISSIONS)


def test_there_are_four_missions():
    assert [mission.name for mission in MISSIONS] == [
        "Mission 1", "Hard Mission", "The Valley", "Pillars",
    ]


# ---------------------------------------------------------------------
# loading the high score at startup
# ---------------------------------------------------------------------

def test_new_game_loads_the_saved_high_score(tmp_path):
    (tmp_path / "score.txt").write_text("42")
    assert Game(20, 10).high_score == 42


def test_high_score_is_zero_on_first_launch(tmp_path):
    assert not (tmp_path / "score.txt").exists()
    assert Game(20, 10).high_score == 0


@pytest.mark.parametrize("contents", ["", "not a number", "-5", "3.5"])
def test_unreadable_score_file_counts_as_zero(tmp_path, contents):
    (tmp_path / "score.txt").write_text(contents)
    assert Game(20, 10).high_score == 0


def test_score_file_with_a_trailing_newline_still_loads(tmp_path):
    (tmp_path / "score.txt").write_text("17\n")
    assert Game(20, 10).high_score == 17


def test_reset_keeps_the_loaded_high_score(monkeypatch, tmp_path):
    monkeypatch.setattr(random, "randint", fixed_random(0))
    (tmp_path / "score.txt").write_text("30")
    game = Game(20, 10)
    game.reset(20, 10)
    assert game.high_score == 30


def test_high_score_survives_closing_and_reopening_the_game(monkeypatch, tmp_path):
    """Play until game over, then start a brand-new Game like a relaunch would."""
    monkeypatch.setattr(random, "randint", fixed_random(6))
    game = Game(2, 10)
    game.reset(2, 10)
    game.high_score = 12
    game.hard_drop()  # fills the 2-row board -> game over -> saved
    assert game.state == "gameover"

    assert Game(20, 10).high_score == 12


def test_a_lower_score_does_not_replace_the_saved_high_score(monkeypatch, tmp_path):
    monkeypatch.setattr(random, "randint", fixed_random(6))
    (tmp_path / "score.txt").write_text("50")
    game = Game(2, 10)
    game.reset(2, 10)
    game.hard_drop()  # game over with a score of 0
    assert game.state == "gameover"
    assert (tmp_path / "score.txt").read_text() == "50"
