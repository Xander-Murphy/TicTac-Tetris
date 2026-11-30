from types import SimpleNamespace

import pygame

import elements.UI.menuElementManager as menu_element_manager_module
from elements.UI.menuElementManager import MenuElementManager
from elements.scenes.menus.missionSelectionScene import create_image_elements


class FakeImage:
    def convert_alpha(self):
        return self

    def get_width(self):
        return 4

    def get_height(self):
        return 3


class FakeButton:
    def __init__(self, x, y, image, screen, scale):
        self.x = x
        self.y = y
        self.image = image
        self.screen = screen
        self.scale = scale
        self.display_calls = 0
        self.click_checks = 0
        self.is_hovering_callback = None

    def display(self):
        self.display_calls += 1

    def is_clicked(self):
        self.click_checks += 1
        return True


def test_mission_menu_elements_use_rendered_text_surfaces(screen):
    elements = create_image_elements()

    assert isinstance(elements["Mission 1 Button"]["surface"], pygame.Surface)
    assert isinstance(elements["Hard Mission Button"]["surface"], pygame.Surface)


def test_enter_loads_and_displays_elements_and_update_dispatches_click(
    monkeypatch, screen
):
    loaded_paths = []
    monkeypatch.setattr(
        menu_element_manager_module.pygame.image,
        "load",
        lambda path: loaded_paths.append(path) or FakeImage(),
    )
    monkeypatch.setattr(menu_element_manager_module, "ImageButton", FakeButton)

    hovered = []
    clicked = []
    text_surface = FakeImage()
    elements = {
        "button": {
            "image": "button.png",
            "position": (50, 50),
            "scale": 2,
            "can click": True,
            "hovering": hovered.append,
            "clicked": clicked.append,
        },
        "logo": {
            "image": "logo.png",
            "position": (10, 10),
            "scale": 1,
            "can click": False,
        },
        "text": {
            "surface": text_surface,
            "position": (50, 50),
            "scale": 1,
            "can click": False,
        },
    }
    scene = SimpleNamespace()
    manager = MenuElementManager(screen, elements)

    manager.enter()

    button = manager.image_buttons["button"]
    logo = manager.image_buttons["logo"]
    text = manager.image_buttons["text"]
    assert loaded_paths == ["button.png", "logo.png"]
    assert (button.x, button.y) == (screen.get_width() // 2 - 4, screen.get_height() // 2 - 3)
    assert text.image is text_surface
    assert button.display_calls == logo.display_calls == 1
    assert text.display_calls == 1

    button.is_hovering_callback()
    manager.update(scene)

    assert hovered == [button]
    assert clicked == [scene]
    assert button.display_calls == logo.display_calls == text.display_calls == 2
    assert button.click_checks == 1
    assert logo.click_checks == 0
    assert text.click_checks == 0
