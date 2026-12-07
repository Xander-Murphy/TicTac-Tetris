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
| UI Overhaul | Tanner | 3 / 3 | Complete |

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

# What Went Well (Team Level)

- **Mission Mode and Challenges are complete** — four missions with a selection menu, and the New Pieces challenge with a x2 score multiplier
- **Quality of Life is complete** — the high score now saves and loads between sessions
- **Cleaner architecture** — six duplicate game scene files became one `GameScene`; missions and menus are defined as data
- **Much stronger testing** — 73 tests at the end of Sprint 1, 220 now, across all four test types
- **Faster reviews at the end** — PR #6 was reviewed and merged within a day

---

# What Went Wrong (Team Level)

- **Branches drifted from main for weeks** — merging the UI and Mission Mode work (PR #5) caused many conflicts, a crash on the Start button, and 29 broken tests
- **Bugs reached main** — the Start button crash, Hard Mission restarting on the wrong board, and a high score that was saved but never loaded
- **Burndown went stale** — weekly reports showed 0/3 features for several weeks
- **Wall kicks were dropped** from Quality of Life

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
| Requirements (planned / done) | 5 / 5 | 6 / 6 |
| Burndown (features / requirements) | 100% / 100% | 100% / 100% |

---

# Team Contributions

| Member | Contributions |
|---|---|
| **Xander Murphy** | Architecture and refactoring, merging branches, test suite and regression tests, `GameScene`, challenge multiplier, new missions, high score loading, documents |
| **Tanner Andrews** | UI overhaul, start/mission/challenge menus, `MenuElementManager`, image buttons, next-piece preview, New Pieces challenge |
| **Joseph Gallucci** | Mission Mode, mission boards and goal row, mission creation tool, quick drop, high score saving |

---

# Team Lessons Learned

- **Merge early and often** — long-lived branches caused our worst week of conflicts and broken tests
- **Tests pay for themselves** — they caught every bug we put back on purpose
- **Data beats duplication** — missions, menus and modes became one line each
- **Review before merging** — most bugs we fixed could have been caught in review

---

# What We Learned (Xander)

| Problem | Solution | Result |
|---|---|---|
| Branches merged late caused a crash, broken mission mode and 29 failing tests | Merged main into the branch, fixed the conflicts, updated every outdated test, and added a regression test for each bug | 220 passing tests; each fixed bug fails a test if it comes back |
| Six game scene files were near-identical copies | Combined them into one `GameScene`, configured with a game class and mission board | Adding a game mode is one line; 215 fewer lines of source |

---

# What We Learned (Tanner)

| Problem | Solution | Result |
|---|---|---|
| Every menu needed its own hand-written button code | Built `MenuElementManager`, which creates a menu's buttons from a list of settings | The mission and challenge menus were added as data, not new code |
| A challenge needed new piece shapes without rewriting the game | Subclassed `Game` and `Piece` and overrode only the shape data | The New Pieces challenge reuses all existing game logic |

---

# What We Learned (Joseph)

| Problem | Solution | Result |
|---|---|---|
| Missions had no way to be won | Added a goal row: a mission ends once that row is cleared | Missions are completable and replayable |
| A single mission didn't offer much variety | Added a harder second board and made the board selectable | More mission content, chosen from the mission menu |

---

# Analysis & Improvement Plan

| Issue | Action |
|---|---|
| Long-lived branches caused painful merges | Merge main into feature branches at least once a week; keep pull requests small |
| Bugs slipped past review | Run `uv run pytest` before opening a pull request; add a regression test with every bug fix |
| Burndown wasn't updated | Recount features and requirements against the plan every week |
| Unfinished UI art | Replace the placeholder buttons and logo before the final submission |

---

# Links

- **Website:** [xander-murphy.github.io/TicTac-Tetris](https://xander-murphy.github.io/TicTac-Tetris/)
- **Repository:** [github.com/Xander-Murphy/TicTac-Tetris](https://github.com/Xander-Murphy/TicTac-Tetris)
- **Video:** [video](https://youtu.be/xw8esudFS2Y?si=tWluBemwi3tjcWwM)
- **User Manual** and **Architecture & Design Document:** in the repository's `docs` folder

---

# Questions?
