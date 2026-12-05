"""
StartScene and GameScene, the one scene every game mode runs in.
StartScene.enter() loads images, so the start-screen tests set fake
buttons on the scene instead. The update() tests swap in a fake Game and UI.
"""

from types import SimpleNamespace

import pytest

from elements.gameLogic.game import Game
from elements.gameLogic.newPieceGame import NewPieceGame
from elements.missionData.mission_data import MISSION_BOARDS, MISSION_GOAL_ROW, MISSIONS
from elements.scenes.gameScene import GameScene, create_game_scenes, mission_scene_name
from elements.scenes.startScene import StartScene

BUTTONS = ("Start Button", "Quit Button", "Mission Button", "Challenge Button")


# ---------------------------------------------------------------------
# start screen
# ---------------------------------------------------------------------

def button(clicked):
    return SimpleNamespace(is_clicked=lambda: clicked, display=lambda: None)


def start_scene_with(screen, clicked=None):
    scene = StartScene(screen)
    scene.menu_element_manager.image_buttons = {
        name: button(name == clicked) for name in BUTTONS
    }
    return scene


@pytest.mark.parametrize("clicked, next_scene", [
    ("Start Button", "endlessScene"),
    ("Mission Button", "missionSelection"),
    ("Challenge Button", "challengeSelection"),
])
def test_start_scene_buttons_change_scene(screen, scene_changes, quit_calls, clicked, next_scene):
    scene = start_scene_with(screen, clicked)
    scene.update()
    assert scene_changes == [(scene, next_scene)]
    assert quit_calls == []


def test_start_scene_quit_button_quits(screen, scene_changes, quit_calls):
    start_scene_with(screen, "Quit Button").update()
    assert quit_calls == ["quit"]
    assert scene_changes == []


def test_start_scene_does_nothing_without_a_click(screen, scene_changes, quit_calls):
    start_scene_with(screen).update()
    assert scene_changes == [] and quit_calls == []


# ---------------------------------------------------------------------
# game scenes (gravity and drawing)
# ---------------------------------------------------------------------

class FakeUI:
    def __init__(self):
        self.pressing_down = False
        self.drawn = []
        self.input_scene = None

    def handle_input(self, game, scene):
        self.input_scene = scene

    def __getattr__(self, name):  # update_UI, draw_game_over_screen, ...
        return lambda *args: self.drawn.append((name, *args))


def game_scene(screen, state, is_mission=False):
    scene = GameScene(screen, "someScene")
    scene.counter, scene.FPS = 0, 25
    scene.game = SimpleNamespace(state=state, board=None, current_piece=None,
                                 score=0, high_score=0, drops=0, is_mission=is_mission,
                                 goal_row=MISSION_GOAL_ROW if is_mission else None)
    scene.game.soft_drop = lambda: setattr(scene.game, "drops", scene.game.drops + 1)
    scene.ui = FakeUI()
    return scene


def drawn_names(scene):
    return [call[0] for call in scene.ui.drawn]


def test_gravity_drops_the_piece_every_half_second(screen):
    scene = game_scene(screen, "start")
    for _ in range(36):  # 36 frames at 25 FPS, a drop every 12
        scene.update()
    assert scene.game.drops == 3


def test_holding_down_drops_every_frame(screen):
    scene = game_scene(screen, "start")
    scene.ui.pressing_down = True
    for _ in range(5):
        scene.update()
    assert scene.game.drops == 5


def test_game_over_screen_has_no_gravity_and_no_board(screen):
    scene = game_scene(screen, "gameover")
    scene.ui.pressing_down = True
    for _ in range(12):
        scene.update()
    assert scene.game.drops == 0
    assert "update_UI" not in drawn_names(scene)
    assert "draw_game_over_screen" in drawn_names(scene)


def test_scene_passes_its_own_name_for_input(screen):
    """GameUI needs the scene name so M can go back to the menu from it."""
    scene = game_scene(screen, "start")
    scene.update()
    assert scene.ui.input_scene == "someScene"


@pytest.mark.parametrize("is_mission, goal_row", [(True, MISSION_GOAL_ROW), (False, None)])
def test_scene_passes_the_goal_row_to_the_ui(screen, is_mission, goal_row):
    scene = game_scene(screen, "start", is_mission)
    scene.update()
    update_call = next(call for call in scene.ui.drawn if call[0] == "update_UI")
    assert update_call[-1] == goal_row


@pytest.mark.parametrize("is_mission", [True, False])
def test_game_over_screen_knows_the_mode(screen, is_mission):
    scene = game_scene(screen, "gameover", is_mission)
    scene.update()
    assert ("draw_game_over_screen", is_mission) in scene.ui.drawn


# ---------------------------------------------------------------------
# entering a game scene
# ---------------------------------------------------------------------

def test_endless_scene_starts_playing_right_away(screen):
    scene = GameScene(screen, "endlessScene")
    scene.enter()
    assert scene.game.state == "start"
    assert scene.game.is_mission is False
    assert type(scene.game) is Game


@pytest.mark.parametrize("mission_board", range(len(MISSION_BOARDS)))
def test_mission_scene_loads_its_board(screen, mission_board):
    scene = GameScene(screen, "someScene", is_mission=True, mission_board=mission_board)
    scene.enter()
    assert scene.game.state == "start"
    assert scene.game.is_mission is True
    assert scene.game.mission_board == mission_board


def test_scene_plays_whichever_game_class_it_is_given(screen):
    scene = GameScene(screen, "someScene", game_class=NewPieceGame)
    scene.enter()
    assert isinstance(scene.game, NewPieceGame)
    assert scene.ui.game is scene.game


def test_entering_again_starts_a_fresh_game(screen):
    scene = GameScene(screen, "someScene")
    scene.enter()
    first = scene.game
    scene.enter()
    assert scene.game is not first


# ---------------------------------------------------------------------
# the list of game modes
# ---------------------------------------------------------------------

def scenes_by_name(screen):
    return {scene.NAME: scene for scene in create_game_scenes(screen)}


def test_every_mode_has_a_game_scene(screen):
    names = set(scenes_by_name(screen))
    assert {"endlessScene", "newPiecesChallenge"} <= names
    assert {mission_scene_name(i) for i in range(len(MISSIONS))} <= names
    assert len(names) == 2 + len(MISSIONS)


def test_every_mission_gets_a_scene_for_its_own_board(screen):
    scenes = scenes_by_name(screen)
    for index in range(len(MISSIONS)):
        scene = scenes[mission_scene_name(index)]
        assert scene.is_mission is True
        assert scene.mission_board == index


def test_challenge_scene_plays_the_new_pieces_game(screen):
    assert scenes_by_name(screen)["newPiecesChallenge"].game_class is NewPieceGame


def test_mission_scene_names_count_from_one():
    assert mission_scene_name(0) == "mission1"
    assert mission_scene_name(3) == "mission4"


# ---------------------------------------------------------------------
# mission selection menu
# ---------------------------------------------------------------------

def test_mission_menu_has_a_button_for_every_mission(screen, scene_changes):
    import pygame
    from elements.scenes.menus.missionSelectionScene import create_mission_buttons

    buttons = create_mission_buttons(pygame.font.SysFont("Calibri", 25, True, False))
    assert list(buttons) == [f"{mission.name} Button" for mission in MISSIONS]

    for index, button in enumerate(buttons.values()):
        button["clicked"]("missionSelection")
        assert scene_changes[-1] == ("missionSelection", mission_scene_name(index))


def test_mission_menu_buttons_do_not_overlap(screen):
    import pygame
    from elements.scenes.menus.missionSelectionScene import create_mission_buttons

    positions = [button["position"] for button in
                 create_mission_buttons(pygame.font.SysFont("Calibri", 25, True, False)).values()]
    assert len(set(positions)) == len(positions)
