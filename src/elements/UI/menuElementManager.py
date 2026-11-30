from typing import Any

import pygame

from .button import ImageButton
from ..scenes.scene import Scene


class MenuElementManager:
    def __init__(
        self,
        screen: pygame.Surface,
        image_elements: dict[str, dict[str, Any]],
    ):
        self.screen = screen
        self.image_elements = image_elements
        self.image_buttons: dict[str, ImageButton] = {}

    def enter(self):
        self.image_buttons = {}
        screen_width, screen_height = self.screen.get_size()

        for name, element in self.image_elements.items():
            has_image = "image" in element
            has_surface = "surface" in element
            if has_image == has_surface:
                raise ValueError(
                    f"Menu element '{name}' must define exactly one of 'image' or 'surface'"
                )

            if has_image:
                image = pygame.image.load(element["image"]).convert_alpha()
            else:
                image = element["surface"]

            position = element["position"]
            scale = element["scale"]
            x = int(screen_width * position[0] / 100 - image.get_width() * scale / 2)
            y = int(screen_height * position[1] / 100 - image.get_height() * scale / 2)

            button = ImageButton(x, y, image, self.screen, scale)
            if element["can click"] and "hovering" in element:
                hover_callback = element["hovering"]
                button.is_hovering_callback = (
                    lambda button=button, callback=hover_callback: callback(button)
                )
            self.image_buttons[name] = button

        for button in self.image_buttons.values():
            button.display()

    def update(self, scene: Scene):
        for button in self.image_buttons.values():
            button.display()

        for name, element in self.image_elements.items():
            if element["can click"] and self.image_buttons[name].is_clicked():
                element["clicked"](scene)