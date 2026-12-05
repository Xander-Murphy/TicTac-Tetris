"""
SceneManager's real scenes load images and build a Game when entered,
so they're swapped for RecordingScene, which only logs its lifecycle calls.
"""

import pytest

import elements.sceneManager as scene_manager_module
from elements.eventManager import EventManager
from elements.sceneManager import SceneManager
from elements.missionData.mission_data import MISSIONS
from elements.scenes.gameScene import mission_scene_name
from elements.scenes.scene import Scene

GAME_SCENE_NAMES = ["endlessScene", "newPiecesChallenge"] + [
    mission_scene_name(i) for i in range(len(MISSIONS))
]


class RecordingScene(Scene):
    def __init__(self, screen, name="default"):
        super().__init__(screen, name)
        self.calls = []

    def enter(self):
        self.calls.append("enter")

    def update(self):
        self.calls.append("update")

    def exit(self):
        self.calls.append("exit")


@pytest.fixture
def manager(monkeypatch, screen):
    for class_name in ("ErrorScene", "StartScene", "ChallengeSelection", "MissionSelection"):
        monkeypatch.setattr(scene_manager_module, class_name, RecordingScene)
    monkeypatch.setattr(
        scene_manager_module,
        "create_game_scenes",
        lambda screen: [RecordingScene(screen, name) for name in GAME_SCENE_NAMES],
    )
    return SceneManager("startScene", screen)


def test_unknown_initial_scene_raises(manager, screen):
    with pytest.raises(KeyError):
        SceneManager("noSuchScene", screen)


def test_change_scene_exits_old_and_enters_new(manager):
    start, game = manager.SCENES["startScene"], manager.SCENES["endlessScene"]
    manager.change_scene(start, "endlessScene")
    assert manager.CURRENT_SCENE is game
    assert start.calls == ["enter", "exit"]
    assert game.calls == ["enter"]


@pytest.mark.parametrize("from_scene, to_scene", [
    ("startScene", "noSuchScene"),  # unknown target
    ("errorScene", "endlessScene"),    # not the current scene
])
def test_invalid_change_scene_raises_and_stays_put(manager, from_scene, to_scene):
    start = manager.CURRENT_SCENE
    with pytest.raises(KeyError):
        manager.change_scene(manager.SCENES[from_scene], to_scene)
    assert manager.CURRENT_SCENE is start


def test_every_scene_is_registered_by_name(manager):
    assert set(manager.SCENES) == {
        "errorScene", "startScene", "challengeSelection", "missionSelection",
        *GAME_SCENE_NAMES,
    }


def test_change_scene_accepts_the_current_scene_by_name(manager):
    manager.change_scene("startScene", "mission1")
    assert manager.CURRENT_SCENE is manager.SCENES["mission1"]


def test_change_scene_by_name_raises_if_that_is_not_the_current_scene(manager):
    start = manager.CURRENT_SCENE
    with pytest.raises(KeyError):
        manager.change_scene("endlessScene", "newPiecesChallenge")
    assert manager.CURRENT_SCENE is start


def test_change_scene_rejects_anything_but_a_scene_or_name(manager):
    with pytest.raises(KeyError):
        manager.change_scene(42, "endlessScene")


def test_event_manager_change_scene_reaches_the_scene_manager(manager):
    EventManager.changeScene("startScene", "newPiecesChallenge")
    assert manager.CURRENT_SCENE is manager.SCENES["newPiecesChallenge"]


def test_update_only_updates_the_current_scene(manager):
    manager.update()
    assert manager.SCENES["startScene"].calls == ["enter", "update"]
    assert manager.SCENES["endlessScene"].calls == []
