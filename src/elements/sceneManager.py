import pygame
from elements.scenes.scene import Scene
from .eventManager import EventManager

from elements.scenes.errorScene import ErrorScene
from elements.scenes.startScene import StartScene

from elements.scenes.gameScene import create_game_scenes

from elements.scenes.menus.challengeSelectionScene import ChallengeSelection
from elements.scenes.menus.missionSelectionScene import MissionSelection

class SceneManager:
    def __init__(self, initScene : str, screen: pygame.Surface):
        self.SCREEN = screen

        # put all scenes here; every game mode comes from create_game_scenes()
        self.all_scenes = [
            ErrorScene(self.SCREEN, "errorScene"),
            StartScene(self.SCREEN, "startScene"),
            ChallengeSelection(self.SCREEN, "challengeSelection"),
            MissionSelection(self.SCREEN, "missionSelection"),
            *create_game_scenes(self.SCREEN),
        ]
        # Dict with SceneName : SceneObject
        self.SCENES = self.get_all_scenes()

        # Add change scene to event manager
        EventManager.onSceneChange.append(self.change_scene)
        
        # start the init scene
        if initScene not in self.SCENES:
            raise KeyError("Initial scene could not be found")
        self.CURRENT_SCENE : Scene = self.SCENES[initScene]

        self.CURRENT_SCENE.enter()

    def get_all_scenes(self):
        myDict = {}

        for scene in self.all_scenes:
            myDict[scene.NAME] = scene
        
        return myDict

    def change_scene(self, current_scene, new_scene = "default"):
        new_scene = self.SCENES.get(new_scene)

        if new_scene is None:
            raise KeyError("New Scene could not be found")

        if isinstance(current_scene, Scene):
            if current_scene != self.CURRENT_SCENE:
                raise KeyError("Current scene does not match")
        elif isinstance(current_scene, str):
            current_scene = self.SCENES.get(current_scene)
            if current_scene != self.CURRENT_SCENE:
                raise KeyError("Current scene does not match or can't be found")
        else:
            raise KeyError("Current scene but pass in Scene object or String name")
        
        self.CURRENT_SCENE.exit()
        self.CURRENT_SCENE = new_scene
        self.CURRENT_SCENE.enter()

    def update(self):
        self.CURRENT_SCENE.update()

        # EXAMPLE - self.EVENTS.append(("change_scene", self, "endlessScene"))

    def get_screen(self):
        return self.SCREEN