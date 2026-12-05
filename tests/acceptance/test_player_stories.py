"""
Acceptance: player stories, played one key press per frame through the
real game scenes with gravity on. Every piece is an O-piece so each
story plays out the same way.
"""

import random

import pygame
import pytest

from elements.missionData.mission_data import (
    HARD_MISSION_FIELD, MISSION_FIELD, PILLARS_MISSION_FIELD, VALLEY_MISSION_FIELD,
)
from elements.scenes.gameScene import create_game_scenes
from grid_helpers import grid_values


@pytest.fixture
def open_scene(screen, send_keys, monkeypatch):
    """open_scene("endlessScene") -> play(*keys), one key per frame."""
    monkeypatch.setattr(random, "randint", lambda a, b: 6)
    scenes = {scene.NAME: scene for scene in create_game_scenes(screen)}

    def open_(name):
        scene = scenes[name]
        scene.enter()

        def play(*keys):
            for key in keys:
                send_keys(key)
                scene.update()
            return scene.game

        return play

    return open_


def fill_bottom_two_rows(play):
    for shift in (-4, -2, 0, 2, 4):
        key = pygame.K_RIGHT if shift > 0 else pygame.K_LEFT
        play(*[key] * abs(shift), pygame.K_SPACE)


def test_player_presses_start_and_is_playing_endless(open_scene):
    game = open_scene("endlessScene")()
    assert game.state == "start"
    assert game.is_mission is False


@pytest.mark.parametrize("scene_name, layout", [
    ("mission1", MISSION_FIELD),
    ("mission3", VALLEY_MISSION_FIELD),
    ("mission4", PILLARS_MISSION_FIELD),
])
def test_player_picks_a_mission_and_gets_its_board(open_scene, scene_name, layout):
    game = open_scene(scene_name)()
    assert game.state == "start"
    assert grid_values(game.board) == layout


def test_player_clears_two_lines_and_scores_four(open_scene):
    play = open_scene("endlessScene")
    fill_bottom_two_rows(play)
    assert play().score == 4


def test_player_clears_two_lines_in_a_challenge_and_scores_eight(open_scene):
    play = open_scene("newPiecesChallenge")
    fill_bottom_two_rows(play)
    assert play().score == 8


def test_player_loses_then_restarts_keeping_their_high_score(open_scene):
    play = open_scene("endlessScene")
    fill_bottom_two_rows(play)
    game = play(*[pygame.K_SPACE] * 10)  # stack to the top
    assert game.state == "gameover"

    game = play(pygame.K_r)
    assert (game.state, game.score, game.high_score) == ("start", 0, 4)


def test_player_loses_the_hard_mission_and_retries_it(open_scene):
    play = open_scene("mission2")
    game = play()
    assert grid_values(game.board) == HARD_MISSION_FIELD
    game.state = "gameover"  # skip straight to losing

    game = play(pygame.K_r)
    assert game.state == "start"
    assert grid_values(game.board) == HARD_MISSION_FIELD


def test_player_quits_from_the_game_over_screen(open_scene, quit_calls):
    play = open_scene("endlessScene")
    play().state = "gameover"
    play(pygame.K_q)
    assert quit_calls == ["quit"]
