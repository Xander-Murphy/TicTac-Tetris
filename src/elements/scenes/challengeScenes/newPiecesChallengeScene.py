import pygame
from ..scene import Scene
from ...gameLogic.game import Game
from ...gameLogic.piece import Piece
from ...UI.gameUI import GameUI
from ...config import Config

class NewPiecesChallenge(Scene):
    def __init__(self, screen: pygame.Surface, name: str = "default"):
        self.SCREEN = screen
        self.NAME = name
        self.EVENTS : list = []

    def enter(self):
                self.counter : int = 0
                self.game = NewPieceGame(20, 10)
                self.ui = GameUI(self.SCREEN, self.game)
                self.FPS = Config.FPS
                self.game.reset(20, 10, is_mission=False)
            
    def update(self):
        self.counter += 1

        if self.counter > 100000:
            self.counter = 0

        if self.game.state == "start" and (self.counter % (self.FPS // 2) == 0 or self.ui.pressing_down):
            self.game.soft_drop()

        self.ui.handle_input(self.game, self.NAME)

        if self.game.state == "start":
            self.ui.update_UI(self.game.board, self.game.current_piece, self.game.score, self.game.high_score, self.game.goal_row)

        if self.game.state == "gameover":
            self.ui.draw_game_over_screen(self.game.is_mission)

    def exit(self):
        pass

class NewPieces(Piece):
    PIECE_SHAPES = {
    # Existing pieces
    0: [[1, 5, 9, 13], [4, 5, 6, 7]],
    1: [[4, 5, 9, 10], [2, 6, 5, 9]],
    2: [[6, 7, 9, 10], [1, 5, 6, 10]],
    3: [[1, 2, 5, 9], [0, 4, 5, 6], [1, 5, 9, 8], [4, 5, 6, 10]],
    4: [[1, 2, 6, 10], [5, 6, 7, 9], [2, 6, 10, 11], [3, 5, 6, 7]],
    5: [[1, 4, 5, 6], [1, 4, 5, 9], [4, 5, 6, 9], [1, 5, 6, 9]],
    6: [[1, 2, 5, 6]],

    # New pieces

    # Short Corner
    7: [
        [0, 1, 4],
        [0, 4, 5],
        [1, 4, 5],
        [0, 1, 5],
    ],

    # Long Corner
    8: [
        [0, 1, 2, 4, 8],
        [0, 4, 8, 9, 10],
        [2, 6, 8, 9, 10],
        [0, 1, 2, 6, 10],
    ],

    # Cap
    9: [
        [0, 1, 2, 4, 6],
        [0, 1, 4, 8, 9],
        [0, 2, 4, 5, 6],
        [0, 1, 5, 8, 9],
    ],

    # T
    10: [
        [0, 1, 2, 5, 9],
        [0, 4, 5, 6, 8],
        [1, 5, 8, 9, 10],
        [2, 4, 5, 6, 10],
    ],

    # P
    11: [
        [0, 1, 4, 5, 8],
        [0, 1, 4, 5, 6],
        [1, 4, 5, 8, 9],
        [0, 1, 2, 5, 6],
    ],

    # Stairs
    12: [
        [1, 2, 4, 5, 8],
        [0, 4, 5, 9, 10],
        [2, 5, 6, 8, 9],
        [0, 1, 5, 6, 10],
    ],
}

class NewPieceGame(Game):
    PIECE_CLASS = NewPieces
    PIECE_SHAPES = NewPieces.PIECE_SHAPES
