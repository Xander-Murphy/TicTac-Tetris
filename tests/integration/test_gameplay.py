"""
Integration: the real SceneManager, game scenes, GameUI, Game, Board and
Piece working together. Only key presses and the screen are faked.
"""

import os
import random

import pygame
import pytest

from elements.eventManager import EventManager
from elements.gameLogic.game import Game
from elements.gameLogic.newPieceGame import NewPieceGame
from elements.missionData.mission_data import MISSION_BOARDS, MISSION_GOAL_ROW, MISSIONS
from elements.scenes.gameScene import mission_scene_name
from elements.sceneManager import SceneManager
from grid_helpers import grid_values, is_filled

REPO_ROOT = os.path.join(os.path.dirname(__file__), "..", "..")


@pytest.fixture
def open_scene(screen, monkeypatch):
    """open_scene("endlessScene") -> a SceneManager showing that scene."""
    monkeypatch.setattr(random, "randint", lambda a, b: 6)  # always an O-piece

    def open_(name):
        manager = SceneManager("errorScene", screen)
        EventManager.changeScene("errorScene", name)
        return manager

    return open_


def current_game(manager):
    return manager.CURRENT_SCENE.game


def test_key_presses_flow_through_to_the_game(open_scene, send_keys):
    manager = open_scene("endlessScene")
    send_keys(pygame.K_RIGHT, pygame.K_RIGHT, pygame.K_SPACE)
    manager.update()

    # O-piece moved two columns right, then locked on the floor
    board = current_game(manager).board
    assert is_filled(board, 19, 6) and is_filled(board, 19, 7)


def test_filling_the_bottom_rows_clears_them_and_scores(open_scene, send_keys):
    manager = open_scene("endlessScene")
    for shift in (-4, -2, 0, 2, 4):  # five O-pieces side by side
        key = pygame.K_RIGHT if shift > 0 else pygame.K_LEFT
        send_keys(*[key] * abs(shift), pygame.K_SPACE)
        manager.update()

    game = current_game(manager)
    assert game.score == 4  # two lines -> 2**2
    assert all(game.board.is_row_empty(row) for row in range(game.height))


def test_mission_piece_lands_on_the_mission_stack(open_scene, send_keys):
    manager = open_scene("mission1")
    send_keys(pygame.K_SPACE)
    manager.update()

    board = current_game(manager).board
    # column 4's highest mission block is row 13, so the O rests on rows 11-12
    assert is_filled(board, 12, 4) and is_filled(board, 11, 4)
    assert not is_filled(board, 10, 4)


def test_start_button_opens_endless_mode_already_playing(open_scene):
    game = current_game(open_scene("endlessScene"))
    assert game.state == "start" and game.is_mission is False


def test_endless_game_over_r_restarts_endless(open_scene, send_keys):
    manager = open_scene("endlessScene")
    game = current_game(manager)
    game.state = "gameover"
    send_keys(pygame.K_r)
    manager.update()
    assert game.state == "start" and game.is_mission is False


@pytest.mark.parametrize("mission_board", range(len(MISSIONS)))
def test_mission_scenes_load_and_restart_on_their_own_board(open_scene, send_keys,
                                                            mission_board):
    manager = open_scene(mission_scene_name(mission_board))
    game = current_game(manager)
    assert grid_values(game.board) == MISSION_BOARDS[mission_board]

    game.state = "gameover"
    send_keys(pygame.K_r)
    manager.update()

    assert game.state == "start"
    assert game.mission_board == mission_board
    assert grid_values(game.board) == MISSION_BOARDS[mission_board]


@pytest.mark.parametrize("scene_name, game_class, expected_score", [
    ("endlessScene", Game, 4),
    ("newPiecesChallenge", NewPieceGame, 8),  # double points in the challenge
])
def test_same_two_line_clear_scores_by_mode(open_scene, send_keys,
                                            scene_name, game_class, expected_score):
    manager = open_scene(scene_name)
    for shift in (-4, -2, 0, 2, 4):  # five O-pieces side by side
        key = pygame.K_RIGHT if shift > 0 else pygame.K_LEFT
        send_keys(*[key] * abs(shift), pygame.K_SPACE)
        manager.update()

    game = current_game(manager)
    assert type(game) is game_class
    assert game.score == expected_score


def test_mission_game_ends_when_the_goal_row_is_cleared(open_scene, send_keys):
    manager = open_scene("mission1")
    game = current_game(manager)
    for cell in game.board.grid[MISSION_GOAL_ROW]:
        cell.clear()
    send_keys(pygame.K_SPACE)
    manager.update()
    assert game.state == "gameover"


def test_m_on_game_over_returns_to_the_main_menu(open_scene, send_keys, monkeypatch):
    # StartScene loads its button images from src/assets, relative to the repo
    monkeypatch.chdir(REPO_ROOT)
    pygame.display.set_mode((1, 1))
    manager = open_scene("endlessScene")
    current_game(manager).state = "gameover"

    send_keys(pygame.K_m)
    manager.update()

    assert manager.CURRENT_SCENE is manager.SCENES["startScene"]
