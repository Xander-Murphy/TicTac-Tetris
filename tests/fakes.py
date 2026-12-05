"""
Test doubles shared by more than one test folder.
"""


class RecordingGame:
    """
    Stands in for Game when testing GameUI. It has the attributes GameUI
    reads, and records every method GameUI calls on it in `calls`, as
    (method name, *arguments).
    """

    SCORE_MULTIPLIER = 1

    def __init__(self, state, is_mission=False, mission_board=0):
        self.state = state
        self.is_mission = is_mission
        self.mission_board = mission_board
        self.calls = []

    def __getattr__(self, name):
        return lambda *args, **kwargs: self.calls.append((name, *args, *kwargs.values()))
