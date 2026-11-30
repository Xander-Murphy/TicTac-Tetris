from elements.gameLogic.piece import PIECE_SHAPES, Piece
from elements.scenes.challengeScenes.newPiecesChallengeScene import (
    NewPieceGame,
    NewPieces,
    NewPiecesChallenge,
)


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
    scene = NewPiecesChallenge(screen)
    scene.enter()

    assert isinstance(scene.game, NewPieceGame)
    assert isinstance(scene.game.current_piece, NewPieces)
