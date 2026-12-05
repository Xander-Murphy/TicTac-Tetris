"""
GameScene is the one scene every game mode runs in.

There used to be a separate, near-identical scene file per mode (endless,
each mission, each challenge). Now a mode is just configuration passed
to GameScene:

- game_class: which Game to play. Polymorphism does the rest - e.g.
  NewPieceGame swaps in new pieces and a higher score multiplier without
  GameScene knowing anything about it.
- is_mission / mission_board: which mission layout to load, if any.

To add a mode, add one line to create_game_scenes() - no new scene file.
"""

import pygame

from .scene import Scene
from ..config import Config
from ..gameLogic.game import Game
from ..gameLogic.newPieceGame import NewPieceGame
from ..missionData.mission_data import MISSIONS
from ..UI.gameUI import GameUI

BOARD_HEIGHT = 20
BOARD_WIDTH = 10


class GameScene(Scene):
    def __init__(
        self,
        screen: pygame.Surface,
        name: str,
        game_class: type[Game] = Game,
        is_mission: bool = False,
        mission_board: int = 0,
    ):
        super().__init__(screen, name)
        self.game_class = game_class
        self.is_mission = is_mission
        self.mission_board = mission_board

    def enter(self):
        self.counter = 0
        self.FPS = Config.FPS
        self.game = self.game_class(BOARD_HEIGHT, BOARD_WIDTH)
        self.ui = GameUI(self.SCREEN, self.game)
        self.game.reset(
            BOARD_HEIGHT,
            BOARD_WIDTH,
            is_mission=self.is_mission,
            mission_board=self.mission_board,
        )

    def update(self):
        self.counter += 1

        if self.game.state == "start" and (self._gravity_tick() or self.ui.pressing_down):
            self.game.soft_drop()

        self.ui.handle_input(self.game, self.NAME)

        if self.game.state == "start":
            self.ui.update_UI(
                self.game.board,
                self.game.current_piece,
                self.game.score,
                self.game.high_score,
                self.game.goal_row,
            )
        elif self.game.state == "gameover":
            self.ui.draw_game_over_screen(self.game.is_mission)

    def _gravity_tick(self):
        """True twice a second: the piece falls one row on each tick."""
        return self.counter % (self.FPS // 2) == 0

    def exit(self):
        pass


def mission_scene_name(index: int) -> str:
    """Scene name for the mission at MISSIONS[index]: mission1, mission2, ..."""
    return f"mission{index + 1}"


def create_game_scenes(screen: pygame.Surface) -> list[GameScene]:
    """Every playable mode. Missions are created from MISSIONS automatically."""
    scenes = [
        GameScene(screen, "endlessScene"),
        GameScene(screen, "newPiecesChallenge", game_class=NewPieceGame),
    ]
    for index in range(len(MISSIONS)):
        scenes.append(
            GameScene(screen, mission_scene_name(index), is_mission=True, mission_board=index)
        )
    return scenes
