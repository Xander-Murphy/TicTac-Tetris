"""
Mission Mode layouts. Kept as its own small module (rather than living
inside game.py or board.py) so that adding a mission just means adding
data here, without touching any logic: append a Mission to MISSIONS and
it gets its own scene and a button on the mission selection menu.

Board values are tile colors (see UI/textures.py); 0 is an empty cell.
"""

from dataclasses import dataclass


MISSION_FIELD = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 5, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 5, 0, 0, 0, 0, 0, 0, 0, 0],
    [5, 5, 3, 0, 0, 0, 6, 6, 6, 0],
    [1, 1, 3, 3, 7, 0, 6, 5, 5, 5],
    [1, 1, 0, 3, 7, 1, 1, 0, 2, 5],
    [6, 6, 6, 6, 7, 1, 1, 0, 2, 2],
    [6, 6, 4, 4, 7, 0, 4, 4, 2, 7],
    [6, 6, 2, 4, 4, 0, 5, 4, 4, 7],
    [1, 1, 2, 2, 3, 3, 5, 0, 0, 7],
    [1, 1, 2, 3, 3, 5, 5, 0, 0, 7],
]

HARD_MISSION_FIELD = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [6, 6, 6, 6, 6, 0, 6, 6, 6, 6],
    [6, 6, 6, 6, 6, 0, 6, 6, 6, 6],
    [6, 6, 6, 6, 6, 0, 6, 6, 6, 6],
    [6, 6, 6, 6, 6, 0, 6, 6, 6, 6],
    [0, 6, 6, 6, 6, 6, 6, 6, 6, 6],
    [0, 6, 6, 6, 6, 6, 6, 6, 6, 6],
    [0, 6, 6, 6, 6, 6, 6, 6, 6, 6],
    [0, 6, 6, 6, 6, 6, 6, 6, 6, 6],
    [6, 6, 0, 6, 6, 6, 6, 6, 6, 6],
    [6, 6, 0, 6, 6, 6, 6, 6, 6, 6],
    [6, 6, 0, 6, 6, 6, 6, 6, 6, 6],
    [6, 6, 0, 6, 6, 6, 6, 6, 6, 6],
    [6, 6, 6, 6, 6, 6, 6, 6, 6, 0],
    [6, 6, 6, 6, 6, 6, 6, 6, 6, 0],
    [6, 6, 6, 6, 6, 6, 6, 6, 6, 0],
    [6, 6, 6, 6, 6, 6, 6, 6, 6, 0],
]

# A 2-wide valley that narrows as it goes down. Fill it from the bottom
# up with O-pieces and vertical I-pieces.
VALLEY_MISSION_FIELD = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [4, 4, 0, 0, 0, 0, 0, 0, 2, 2],
    [4, 4, 0, 0, 0, 0, 0, 0, 2, 2],
    [4, 4, 1, 0, 0, 0, 0, 3, 2, 2],
    [5, 5, 1, 0, 0, 0, 0, 3, 7, 7],
    [5, 5, 1, 1, 0, 0, 3, 3, 7, 7],
    [6, 6, 6, 1, 0, 0, 3, 7, 7, 7],
    [6, 6, 2, 2, 0, 0, 5, 5, 5, 1],
    [3, 3, 2, 2, 0, 0, 5, 4, 4, 1],
    [3, 3, 3, 2, 0, 0, 4, 4, 1, 1],
]

# Four pillars with three 2-wide wells between them. Every well has to be
# filled to the same height before a row clears. The bottom two rows have
# holes buried under the pillars, so they can't be cleared - only the
# pillars above them need to go.
PILLARS_MISSION_FIELD = [
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0, 0],
    [7, 0, 0, 1, 0, 0, 4, 0, 0, 2],
    [7, 0, 0, 1, 0, 0, 4, 0, 0, 2],
    [7, 0, 0, 1, 0, 0, 4, 0, 0, 2],
    [7, 0, 0, 1, 0, 0, 4, 0, 0, 2],
    [7, 0, 0, 1, 0, 0, 4, 0, 0, 2],
    [6, 6, 6, 0, 3, 3, 5, 5, 5, 5],
    [6, 3, 3, 3, 3, 5, 0, 2, 2, 2],
]


@dataclass(frozen=True)
class Mission:
    name: str     # shown on the mission selection menu
    layout: list  # starting board, rows of tile colors


# Every mission, in menu order. Add a layout above and a Mission here -
# no logic changes needed.
MISSIONS = (
    Mission("Mission 1", MISSION_FIELD),
    Mission("Hard Mission", HARD_MISSION_FIELD),
    Mission("The Valley", VALLEY_MISSION_FIELD),
    Mission("Pillars", PILLARS_MISSION_FIELD),
)

# Just the layouts, indexed the same way as MISSIONS.
MISSION_BOARDS = tuple(mission.layout for mission in MISSIONS)

# Mission goal: the game ends once this row has been fully cleared out.
MISSION_GOAL_ROW = 17
