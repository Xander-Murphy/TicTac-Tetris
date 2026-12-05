"""
The "New Pieces" challenge: the same game with 6 extra piece shapes.

NewPieces and NewPieceGame only override data (the shape table and the
score multiplier), so all of Piece's and Game's behavior is inherited
unchanged - the Open/Closed principle in action. Kept in gameLogic (not
in a scene file) because it's game logic with no pygame dependency.
"""

from elements.gameLogic.game import Game
from elements.gameLogic.piece import Piece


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

    # Challenges are harder, so every line cleared is worth double
    SCORE_MULTIPLIER = 2
