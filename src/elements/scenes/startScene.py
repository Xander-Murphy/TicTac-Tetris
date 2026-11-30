import pygame
from .scene import Scene
from ..UI.button import ImageButton
from ..UI.menuElementManager import MenuElementManager
from ..eventManager import EventManager

def highlight(button: ImageButton):
     pygame.draw.rect(button.screen, "red", button.collisionBox, width=2)

ImageElements = { 
     # Positions are percentage based
     # Positions are concidered from the center
     # If the position is (50, 30) the center of the image is in the center and 30% from the top
     "Start Button": {
          "image" : 'src/assets/ResizedStartButtonPlaceholder.png',
          "position" : (50, 45),
          "scale" : 8,
          "can click" : True,
          "hovering" : highlight,
          "clicked" : lambda scene: EventManager.changeScene(scene, "endlessTestScene"),
     },
     "Challenge Button" : {
          "image" : 'src/assets/ChallengeButtonPlaceholder.png',
          "position" : (50, 60),
          "scale" : 8,
          "can click" : True,
          "hovering" : highlight,
          "clicked" : lambda scene: EventManager.changeScene(scene, "challengeSelection"),
     },
     "Mission Button" : {
          "image" : 'src/assets/MissionButtonPlaceholder.png',
          "position" : (50, 75),
          "scale" : 8,
          "can click" : True,
          "hovering" : highlight,
          "clicked" : lambda scene: EventManager.changeScene(scene, "missionSelection"),
     },
     "Quit Button" : {
          "image" : 'src/assets/QuitButtonPlaceholder.png',
          "position" : (50, 90),
          "scale" : 8,
          "can click" : True,
          "hovering" : highlight,
          "clicked" : lambda scene: EventManager.quitGame(),
     },
     "Logo" : {
          "image" : 'src/assets/Tic-TacTetrisLogoPlaceholder.png',
          "position" : (50, 20),
          "scale" : 13,
          "can click" : False,
     },
}

class StartScene(Scene):
    def __init__(self, screen: pygame.Surface, name: str = "startScene"):
          super().__init__(screen, name)
          self.menu_element_manager = MenuElementManager(self.SCREEN, ImageElements)
    
    def enter(self):
     self.SCREEN.fill("blue")
     self.menu_element_manager.enter()

    def update(self):
     self.SCREEN.fill("blue")
     self.menu_element_manager.update(self)

    def exit(self):
        self.SCREEN.fill("white")