import pygame
from ..scene import Scene
from ...UI.button import ImageButton
from ...UI.menuElementManager import MenuElementManager
from ...eventManager import EventManager
from ...missionData.mission_data import MISSIONS
from ..gameScene import mission_scene_name

# Mission buttons are laid out in a grid, filling each row left to right
MISSION_COLUMNS = (30, 70)  # x positions, as % of the screen width
FIRST_ROW_Y = 35            # % of the screen height
ROW_SPACING = 15            # % of the screen height

def highlight(button: ImageButton):
     pygame.draw.rect(button.screen, "red", button.collisionBox, width=2)

def go_to_mission(index):
     return lambda scene: EventManager.changeScene(scene, mission_scene_name(index))

def create_mission_buttons(font):
     """One button per mission in MISSIONS, so new missions show up here automatically."""
     buttons = {}
     for index, mission in enumerate(MISSIONS):
          row, column = divmod(index, len(MISSION_COLUMNS))
          buttons[f"{mission.name} Button"] = {
               "surface": font.render(mission.name, True, "white"),
               "position": (MISSION_COLUMNS[column], FIRST_ROW_Y + row * ROW_SPACING),
               "scale": 1,
               "can click": True,
               "hovering": highlight,
               "clicked": go_to_mission(index),
          }
     return buttons

def create_image_elements():
     font = pygame.font.SysFont("Calibri", 25, True, False)
     return {
          # Positions are percentage based and centered on each element.
          "Back Button": {
               "image": "src/assets/BackButton.png",
               "position": (12, 5),
               "scale": 8,
               "can click": True,
               "hovering": highlight,
               "clicked": lambda scene: EventManager.changeScene(scene, "startScene"),
          },
          **create_mission_buttons(font),
     }

class MissionSelection(Scene):
    def __init__(self, screen: pygame.Surface, name: str = "missionSelection"):
          super().__init__(screen, name)
    
    def enter(self):
     self.SCREEN.fill("blue")
     self.menu_element_manager = MenuElementManager(
          self.SCREEN, create_image_elements()
     )
     self.menu_element_manager.enter()

    def update(self):
     self.SCREEN.fill("blue")
     self.menu_element_manager.update(self)

    def exit(self):
        self.SCREEN.fill("white")