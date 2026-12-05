import random

from elements.gameLogic.game import Game
from elements.gameLogic.newPieceGame import NewPieceGame, NewPieces
from elements.gameLogic.piece import PIECE_SHAPES, Piece
from elements.scenes.gameScene import GameScene
from grid_helpers import board_from_rows


def test_new_pieces_inherit_piece_behavior_with_their_own_shape_table():
    assert NewPieces.PIECE_SHAPES is not PIECE_SHAPES

    piece = NewPieces(piece_type=3, x=2, y=1)
    assert isinstance(piece, Piece)
    assert piece.image() is NewPieces.PIECE_SHAPES[3][0]

    piece.rotate()
    assert piece.rotation == 1
    assert piece.image() is NewPieces.PIECE_SHAPES[3][1]


def test_new_piece_game_creates_new_pieces_for_current_and_next():
    game = NewPieceGame(20, 10)
    assert game.PIECE_SHAPES is NewPieces.PIECE_SHAPES
    assert isinstance(game.next_piece, NewPieces)

    game.reset(20, 10)

    assert isinstance(game.current_piece, NewPieces)
    assert isinstance(game.next_piece, NewPieces)


def test_new_pieces_challenge_uses_the_specialized_game(screen):
    scene = GameScene(screen, "newPiecesChallenge", game_class=NewPieceGame)
    scene.enter()

    assert isinstance(scene.game, NewPieceGame)
    assert isinstance(scene.game.current_piece, NewPieces)


# ---------------------------------------------------------------------
# score multiplier
# ---------------------------------------------------------------------

def test_challenge_score_multiplier_is_higher_than_normal():
    assert Game.SCORE_MULTIPLIER == 1
    assert NewPieceGame.SCORE_MULTIPLIER > Game.SCORE_MULTIPLIER


def clear_two_lines(game_class, monkeypatch):
    """Drop an O-piece into the gap that completes the bottom two rows."""
    monkeypatch.setattr(random, "randint", lambda a, b: 6)  # always an O-piece
    game = game_class(20, 10)
    game.reset(20, 10)
    nearly_full = [1, 1, 1, 1, 0, 0, 1, 1, 1, 1]  # the O lands in columns 4-5
    game.board = board_from_rows([[0] * 10] * 18 + [nearly_full] * 2)
    game.hard_drop()
    return game


def test_normal_game_scores_lines_squared(monkeypatch):
    assert clear_two_lines(Game, monkeypatch).score == 4


def test_challenge_game_scores_double(monkeypatch):
    assert clear_two_lines(NewPieceGame, monkeypatch).score == 8


def test_challenge_multiplier_counts_toward_the_high_score(monkeypatch):
    game = clear_two_lines(NewPieceGame, monkeypatch)
    assert game.high_score == 8
