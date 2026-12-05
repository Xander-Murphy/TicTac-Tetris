"""
Regression tests: one section per bug we found and fixed.

Each test failed while its bug was still in the code, so if one of these
starts failing, that bug has come back.

When you fix a bug, add a section here with a test that fails without
the fix, and say what the bug was and which pull request fixed it.
"""

import random

import pygame
import pytest

from elements.UI.gameUI import GameUI
from elements.gameLogic.game import Game
from elements.gameLogic.piece import PIECE_SHAPES, Piece
from elements.missionData.mission_data import MISSION_BOARDS, MISSION_GOAL_ROW
from elements.scenes.gameScene import GameScene, create_game_scenes
from fakes import RecordingGame
from grid_helpers import grid_values


def always_o_piece(monkeypatch):
    monkeypatch.setattr(random, "randint", lambda a, b: 6)


# ---------------------------------------------------------------------
# PR #5: piece colors were random
# A piece's color was picked with random.randint, so the same shape
# showed up in different colors.
# ---------------------------------------------------------------------

def test_same_piece_type_always_gets_the_same_color():
    for piece_type in PIECE_SHAPES:
        colors = {Piece(piece_type=piece_type, x=0, y=0).color for _ in range(50)}
        assert len(colors) == 1


# ---------------------------------------------------------------------
# PR #5: the Start button crashed the game
# The scene behind the Start button used self.PhysicsUpdate, which didn't
# exist, so pressing Start and then R raised an AttributeError.
# ---------------------------------------------------------------------

@pytest.mark.parametrize("scene", create_game_scenes(None), ids=lambda scene: scene.NAME)
def test_every_game_mode_can_be_played_without_crashing(screen, send_keys, monkeypatch, scene):
    always_o_piece(monkeypatch)
    scene.SCREEN = screen
    scene.enter()
    for key in (pygame.K_UP, pygame.K_LEFT, pygame.K_RIGHT, pygame.K_DOWN, pygame.K_SPACE) * 4:
        send_keys(key)
        scene.update()

    scene.game.state = "gameover"
    send_keys(pygame.K_r)  # restart from the game-over screen
    scene.update()
    assert scene.game.state == "start"


# ---------------------------------------------------------------------
# PR #5 merge: mission mode started as endless mode
# After merging, Game.reset() took (height, width, mission_board,
# is_mission) but the scene still called reset(20, 10, True), so True
# landed in mission_board and every "mission" was an empty endless board.
# ---------------------------------------------------------------------

@pytest.mark.parametrize("mission_board", range(len(MISSION_BOARDS)))
def test_mission_scene_plays_mission_mode_on_its_board(screen, mission_board):
    scene = GameScene(screen, "someScene", is_mission=True, mission_board=mission_board)
    scene.enter()
    assert scene.game.state == "start"
    assert scene.game.is_mission is True
    assert scene.game.mission_board == mission_board
    assert grid_values(scene.game.board) == MISSION_BOARDS[mission_board]


# ---------------------------------------------------------------------
# PR #5 merge: clearing the mission goal row didn't end the mission
# The check compared the row to [0, 0, ...], but the board now holds
# Cell objects, so the comparison was always false.
# ---------------------------------------------------------------------

def test_mission_ends_once_the_goal_row_is_cleared(monkeypatch):
    always_o_piece(monkeypatch)
    game = Game(20, 10)
    game.reset(20, 10, is_mission=True)
    for cell in game.board.grid[MISSION_GOAL_ROW]:
        cell.clear()
    game.hard_drop()  # any lock checks the goal row
    assert game.state == "gameover"


# ---------------------------------------------------------------------
# PR #7: Hard Mission restarted on the Mission 1 board
# R restarted with the board chosen by a Left/Right picker on the
# game-over screen, which always started at board 0.
# ---------------------------------------------------------------------

@pytest.mark.parametrize("mission_board", range(len(MISSION_BOARDS)))
def test_r_restarts_a_mission_on_the_same_board(screen, send_keys, mission_board):
    game = RecordingGame("gameover", is_mission=True, mission_board=mission_board)
    send_keys(pygame.K_r)
    GameUI(screen, game).handle_input(game)
    assert game.calls == [("reset", 20, 10, True, mission_board)]


# ---------------------------------------------------------------------
# PR #8: the high score reset every time the game launched
# The high score was saved to score.txt but never read back.
# (Tests run in a temporary folder - see conftest.py.)
# ---------------------------------------------------------------------

def test_high_score_survives_closing_and_reopening_the_game(monkeypatch):
    always_o_piece(monkeypatch)
    game = Game(2, 10)
    game.reset(2, 10)
    game.high_score = 12
    game.hard_drop()  # fills the 2-row board -> game over -> saved
    assert game.state == "gameover"

    assert Game(20, 10).high_score == 12  # a brand-new Game, like a relaunch
