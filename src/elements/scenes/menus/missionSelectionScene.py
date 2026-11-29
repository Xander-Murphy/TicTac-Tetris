import pygame
from ..scene import Scene
from ...UI.button import ImageButton
from ...UI.menuElementManager import MenuElementManager
from ...eventManager import EventManager

def highlight(button: ImageButton):
     pygame.draw.rect(button.screen, "red", button.collisionBox, width=2)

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
          "Mission 1 Button": {
               "surface": font.render("Mission 1", True, "white"),
               "position": (20, 40),
               "scale": 1,
               "can click": True,
               "hovering": highlight,
               "clicked": lambda scene: EventManager.changeScene(scene, "firstMission"),
          },
          "Hard Mission Button": {
               "surface": font.render("Hard Mission", True, "white"),
               "position": (40, 40),
               "scale": 1,
               "can click": True,
               "hovering": highlight,
               "clicked": lambda scene: EventManager.changeScene(scene, "hardMission"),
          },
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