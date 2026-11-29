import pygame

class Texture:
    @classmethod
    def getTileTexture(cls, value : int):
        Colors = (
            (0, 0, 0),       # 0 - Default color
            (0, 240, 240),   # 1 - Cyan
            (207, 54, 22),   # 2 - Red
            (138, 234, 40),  # 3 - Green
            (0, 0, 240),     # 4 - Blue
            (221, 164, 34),  # 5 - Orange
            (136, 44, 237),  # 6 - Purple
            (241, 239, 47),  # 7 - Yellow
            (255, 105, 180), # 8 - Pink
            (139, 69, 19),   # 9 - Brown
            (255, 255, 255), # 10 - White
            (0, 128, 128),   # 11 - Teal
            (128, 128, 128), # 12 - Gray
            (239, 191, 4),   # 13 - Gold
        )
        return Colors[value % len(Colors)]

    @classmethod
    def setCellTexture(cls, surface : pygame.Surface, value : int):
        color = cls.getTileTexture(value)
        surface_size = surface.size
        pygame.draw.rect(
            surface,
            color,
            [
                1,
                1,
                surface_size[0] - 2,
                surface_size[1] - 2,
            ],
        )