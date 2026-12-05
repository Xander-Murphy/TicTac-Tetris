---
marp: true
paginate: true
html: true
style: |
  section { font-size: 26px; }
  pre { font-size: 20px; }
  table { font-size: 22px; }
---

# TicTac Tetris — Architecture & Design Document

**ASE 420** · Xander Murphy, Joseph Gallucci, Tanner Andrews

How the game is structured, why, and which design principles it applies.

---

# Overview

TicTac Tetris started as a single procedural script with global variables. We refactored it into an object-oriented structure with three goals:

- **Separate responsibilities** — game rules, drawing and screens live in different classes
- **Make it testable** — the game logic has no pygame dependency, so it can be unit tested
- **Make it extensible** — new missions, challenges and modes are added as data or one-line configuration

---

# Layers

```text
main.py                       game loop: 25 frames per second
   │
SceneManager  ◄── EventManager (observer: scene changes, quit)
   │
Scenes        StartScene · MissionSelection · ChallengeSelection
              GameScene (one class for every game mode) · ErrorScene
   │
UI            GameUI · MenuElementManager · Button/ImageButton
              DataDisplay · Texture                 ── pygame
   │
Game logic    Game · NewPieceGame · Board · Cell · Piece · NewPieces
              mission_data (MISSIONS)               ── no pygame
```

Each layer only talks to the layer below it. Scenes never talk to each other directly: they ask `EventManager` to change scene.

---

# Folder structure

```text
src/
  main.py                    starts pygame and the SceneManager
  elements/
    config.py                screen size and FPS
    eventManager.py          scene-change and quit events
    sceneManager.py          owns every scene, switches between them
    scenes/                  scene.py (base), startScene, gameScene,
                             errorScene, menus/ (mission + challenge)
    UI/                      gameUI, menuElementManager, button,
                             dataDisplay, textures
    gameLogic/               game, newPieceGame, board, cell, piece
    missionData/             mission_data.py (all mission layouts)
  assets/                    button and logo images
tests/                       unit/ integration/ acceptance/ regression/
```

---

# Game logic

| Class | Responsibility |
|---|---|
| `Game` | Game state, score, high score, current/next piece; moving, rotating, dropping and locking pieces; ending the game |
| `NewPieceGame` | A `Game` with extra shapes and `SCORE_MULTIPLIER = 2` |
| `Board` | The grid of cells: collisions, locking pieces, clearing full rows |
| `Cell` | One square: empty or filled, and its color |
| `Piece` / `NewPieces` | A shape's type, position, rotation and color |
| `mission_data` | `MISSIONS`: each mission's name and starting layout, and the goal row |

None of these import pygame, so they are tested without a window.

---

# Scenes and UI

| Class | Responsibility |
|---|---|
| `SceneManager` | Creates every scene and switches the current one (`exit` → `enter`) |
| `Scene` | Base class: `enter()`, `update()` once per frame, `exit()` |
| `GameScene` | Runs any game mode: gravity, input, drawing |
| `StartScene`, `MissionSelection`, `ChallengeSelection` | Menus |
| `GameUI` | Draws the board, piece, score box and next piece; handles keys |
| `MenuElementManager` | Builds a menu's buttons from a list of settings |
| `EventManager` | Notifies listeners when a scene should change or the game should quit |

---

# Scene flow

```text
              ┌──────────── Start ───────► endlessScene
              │
StartScene ───┼── Challenge ► ChallengeSelection ─► newPiecesChallenge
              │
              ├── Mission ──► MissionSelection ───► mission1 … mission4
              │
              └── Quit

Any game scene, on game over:   R = restart same mode
                                M = back to StartScene
                                Q = quit
```

---

# One scene for every game mode

Endless, every mission and the challenge all run in **one class**, `GameScene`. A mode is just configuration:

```python
def create_game_scenes(screen):
    scenes = [
        GameScene(screen, "endlessScene"),
        GameScene(screen, "newPiecesChallenge", game_class=NewPieceGame),
    ]
    for index in range(len(MISSIONS)):
        scenes.append(GameScene(screen, mission_scene_name(index),
                                is_mission=True, mission_board=index))
    return scenes
```

This replaced six near-identical scene files. Adding a mode is one line.

---

# Adding content without changing logic

**A new mission** — add a layout and one `Mission` entry. It gets its own scene and a menu button automatically:

```python
MISSIONS = (
    Mission("Mission 1", MISSION_FIELD),
    Mission("Hard Mission", HARD_MISSION_FIELD),
    Mission("The Valley", VALLEY_MISSION_FIELD),
    Mission("Pillars", PILLARS_MISSION_FIELD),
)
```

**A new challenge** — subclass `Game` and override data only:

```python
class NewPieceGame(Game):
    PIECE_CLASS = NewPieces
    PIECE_SHAPES = NewPieces.PIECE_SHAPES
    SCORE_MULTIPLIER = 2
```

---

# Design principles — SOLID

| Principle | Where |
|---|---|
| **Single Responsibility** | `Game` holds the rules, `Board` the grid, `GameUI` the drawing and keys, `GameScene` the frame-by-frame flow |
| **Open/Closed** | New missions are data in `MISSIONS`; new challenges override `Game`'s data; new menus are button settings for `MenuElementManager` |
| **Liskov Substitution** | `NewPieceGame` and `NewPieces` work anywhere `Game` and `Piece` do — `GameScene` and `GameUI` don't know the difference |
| **Interface Segregation** | Scenes only implement `enter`, `update` and `exit` |
| **Dependency Inversion** | `GameScene` is given its game class instead of creating a specific one; scenes signal changes through `EventManager` instead of calling `SceneManager` |

---

# Object-oriented principles

| Principle | Where |
|---|---|
| **Abstraction** | `Scene` defines what every screen does; `Game` hides how pieces lock and rows clear |
| **Encapsulation** | `Board.is_row_empty()` and `is_cell_occupied()` answer questions about the grid so other code doesn't read cells directly |
| **Inheritance** | `ImageButton(Button)`, `NewPieceGame(Game)`, `NewPieces(Piece)`, every screen extends `Scene` |
| **Polymorphism** | `GameScene` plays whatever `game_class` it gets; scoring uses `self.SCORE_MULTIPLIER`, which subclasses override |
| **Composition** | `GameScene` has a `Game` and a `GameUI`; a `Board` is made of `Cell`s; a menu has a `MenuElementManager` |

---

# Design patterns

- **Observer** — `EventManager` keeps lists of listeners for scene changes and quitting. `SceneManager` and `main.py` subscribe; scenes publish.
- **State** — `SceneManager` holds the current `Scene` and delegates each frame to it. `Game.state` (`"start"` / `"gameover"`) decides what `GameScene` draws.
- **Factory** — `create_game_scenes()` builds every game mode; `create_mission_buttons()` builds one menu button per mission.
- **Data-driven configuration** — missions, menus and challenge rules are data, not code.

---

# Testing

| Type | Folder | Covers |
|---|---|---|
| Unit | `tests/unit` | Each class on its own (board, game, pieces, UI, scenes, menus) |
| Integration | `tests/integration` | Real scenes, UI and game logic together, driven by key presses |
| Acceptance | `tests/acceptance` | Player stories, e.g. "loses the Hard Mission and retries it" |
| Regression | `tests/regression` | One test per bug we fixed, so it can't come back |

Shared helpers: `tests/conftest.py` (isolates every test), `grid_helpers.py`, `fakes.py`.

Run everything with `uv run pytest`.
