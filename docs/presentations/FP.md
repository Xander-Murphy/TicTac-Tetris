---
marp: true
paginate: true
html: true
style: |
  table { font-size: 24px; }
  pre { font-size: 20px; }
---

# TicTac Tetris
## Final Presentation

**ASE 420** · Xander Murphy, Joseph Gallucci, Tanner Andrews

---

# The Problem

We started with a bare-bones Tetris game: one procedural script, global variables everywhere, no menus and no tests.

**Our goal:** use software design principles to turn it into a maintainable game, then add new features on top.

---

# Features

| Feature | Owner | Requirements | Status |
|---|---|---|---|
| Mission Mode | Joseph | 3 / 3 | Complete |
| Challenges | Tanner | 3 / 3 | Complete |
| Quality of Life | Joseph | 2 / 2 | Complete |
| UI Overhaul | Tanner | 2 / 3 | Complete |

**4 / 4 features · 11 / 11 requirements**

---

# Demo — Menus

![w:480](../images/start.png) ![w:480](../images/mission-select.png)

Start, Challenge, Mission and Quit — every menu is built from a list of button settings.

---

# Demo — Mission Mode

![bg right:40% contain](../images/mission-pillars.png)

- Four missions: **Mission 1**, **Hard Mission**, **The Valley**, **Pillars**
- Each starts with blocks on the board
- Clear the **red goal row** to win
- **R** replays the same mission

---

# Demo — New Pieces Challenge

![bg right:40% contain](../images/challenge.png)

- Six new shapes on top of the classic seven
- **x2 score multiplier**, shown on the score box
- Built by subclassing `Game` and changing only its data

---

# Demo — Quality of Life

![bg right:40% contain](../images/game-over.png)

- **Quick drop** with Space
- **Next piece** preview
- **High score** saved to `score.txt` and loaded on the next launch
- Game over: **R** restart · **M** menu · **Q** quit

---

# Architecture

```text
main.py                       game loop: 25 frames per second
   │
SceneManager  ◄── EventManager (observer: scene changes, quit)
   │
Scenes        StartScene · MissionSelection · ChallengeSelection
              GameScene (one class for every game mode)
   │
UI            GameUI · MenuElementManager · Buttons     ── pygame
   │
Game logic    Game · NewPieceGame · Board · Cell · Piece ── no pygame
              mission_data (MISSIONS)
```

Game logic has no pygame dependency, so it is fully unit tested.

---

# Refactoring Highlights

| Before | After |
|---|---|
| One procedural script with globals | Separate `Game`, `Board`, `Piece`, `Cell` classes |
| A scene file per game mode (6 copies) | One `GameScene`, configured per mode |
| Mission boards picked by `if` statements | A `MISSIONS` list — a new mission is one entry |
| Hand-written button code per menu | `MenuElementManager` builds menus from settings |

---

# Design Principles

- **Single Responsibility** — rules in `Game`, grid in `Board`, drawing and keys in `GameUI`
- **Open/Closed** — new missions and challenges are added as data or subclasses
- **Liskov Substitution** — `NewPieceGame` works anywhere `Game` does
- **Dependency Inversion** — `GameScene` is given its game class
- **Inheritance & Polymorphism** — `NewPieceGame(Game)` overrides `SCORE_MULTIPLIER`
- **Composition** — `GameScene` has a `Game` and a `GameUI`; a `Board` is made of `Cell`s
- **Observer pattern** — scenes change through `EventManager`

---

# Testing

| Type | Tests | What they check |
|---|---|---|
| Unit | 181 | Each class on its own |
| Integration | 13 | Scenes, UI and logic together, driven by key presses |
| Acceptance | 9 | Player stories from start to finish |
| Regression | 17 | One test for every bug we fixed |
| **Total** | **220** | All passing — up from 73 after Sprint 1 |

---

# Metrics

| | Sprint 1 | Sprint 2 |
|---|---|---|
| Lines of code | 1,376 | 3,642 (1,508 source + 2,134 tests) |
| Tests | 73 | 220 |
| Features (planned / done) | 1 / 1 | 3 / 2 |
| Requirements (planned / done) | 5 / 5 | 6 / 5 |
| Burndown (features / requirements) | 100% / 100% | 100% / 100% |

---

# Team Contributions

| Member | Contributions |
|---|---|
| **Xander Murphy** | Architecture and refactoring, merging branches, test suite and regression tests, `GameScene`, challenge multiplier, new missions, high score loading, documents |
| **Tanner Andrews** | UI overhaul, start/mission/challenge menus, `MenuElementManager`, image buttons, next-piece preview, New Pieces challenge |
| **Joseph Gallucci** | Mission Mode, mission boards and goal row, mission creation tool, quick drop, high score saving |

---

# Lessons Learned

- **Merge early and often** — long-lived branches caused our worst week of conflicts and broken tests
- **Tests pay for themselves** — they caught every bug we put back on purpose
- **Data beats duplication** — missions, menus and modes became one line each
- **Review before merging** — most bugs we fixed could have been caught in review

---

# Links

- **Website:** [xander-murphy.github.io/TicTac-Tetris](https://xander-murphy.github.io/TicTac-Tetris/)
- **Repository:** [github.com/Xander-Murphy/TicTac-Tetris](https://github.com/Xander-Murphy/TicTac-Tetris)
- **User Manual** and **Architecture & Design Document:** in the repository's `docs` folder

---

# Questions?
