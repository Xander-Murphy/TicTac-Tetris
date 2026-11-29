"""Unit tests for UI/textures.py - tile colors and drawing a cell."""

import pygame

from elements.UI.textures import Texture
from elements.gameLogic.piece import PIECE_SHAPES, Piece


def test_default_tile_uses_the_palette_default():
    assert Texture.getTileTexture(0) == (0, 0, 0)


def test_every_piece_color_has_a_texture():
    for piece_type in PIECE_SHAPES:
        color = Piece(piece_type=piece_type, x=0, y=0).color
        assert len(Texture.getTileTexture(color)) == 3


def test_piece_textures_are_all_different():
    textures = [
        Texture.getTileTexture(Piece(piece_type=piece_type, x=0, y=0).color)
        for piece_type in PIECE_SHAPES
    ]
    assert len(set(textures)) == len(textures)


def test_extended_texture_indices_are_supported():
    assert Texture.getTileTexture(8) == (255, 105, 180)


def test_texture_indices_wrap_at_the_end_of_the_palette():
    assert Texture.getTileTexture(14) == Texture.getTileTexture(0)


def test_set_cell_texture_fills_inside_a_one_pixel_border():
    surface = pygame.Surface((10, 10))
    surface.fill((0, 0, 0))
    Texture.setCellTexture(surface, 4)
    assert surface.get_at((5, 5))[:3] == Texture.getTileTexture(4)
    assert surface.get_at((0, 0))[:3] == (0, 0, 0)  # border left alone
