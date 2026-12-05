---
marp: true
paginate: true
html: true
---

# Sprint 1 Retrospective (S1R)
## TicTac Tetris

**ASE 420** · Xander Murphy, Joseph Gallucci, Tanner Andrews

Sprint 1: Weeks 1–8

---

# Sprint 1 Goals

- Set up the project and GitHub repository
- Analyze the design problems in the original Tetris code
- Refactor the base game into an object-oriented structure
- Start building the planned features

---

# What Went Well (Team Level)

- Refactored the base game from one procedural script into separate classes
- Fixed the issues the original code had
- Delivered quality deliverables: reports, presentation, documents
- Finished every feature and requirement planned for the sprint

---

# What Went Wrong (Team Level)

- File permission issues at the start of the project
- Problems installing and running the pygame dependency
- Progress wasn't shared with the rest of the team often enough

---

# What We Learned (Xander)

| Problem | Solution | Result |
|---|---|---|
| The original prototype code was disorganized and hard to read or extend | Refactored the codebase into multiple files with one responsibility each | A separated, clean codebase the team could work in |

---

# What We Learned (Tanner)

| Problem | Solution | Result |
|---|---|---|
| Wanted to extend the existing `Button` class to support image-based buttons while keeping its current behavior | Applied the Open/Closed Principle: an `ImageButton` subclass inherits `Button` and adds its own constructor and image behavior | The game supports a new button type without modifying existing `Button` code |

---

# What We Learned (Joseph)

| Problem | Solution | Result |
|---|---|---|
| Creating new missions by hand was slow and duplicated a lot of code | Built a tool that lets developers create prefilled boards through a simple UI | Missions can be added without writing extra code |

---

# Analysis & Improvement Plan

| Issue | Action for Sprint 2 |
|---|---|
| Progress and blockers weren't shared | Post status and blockers on Discord every week |
| Little collaboration on each other's work | Review each other's pull requests |
| Sprint 2 scope wasn't defined | Set clear features and requirements for Sprint 2 up front |

---

# Weekly Progress

| Week | Work |
|---|---|
| 1–4 | Team formation and GitHub repository setup |
| 5 | Major refactor of the codebase; started feature development |
| 6 | Title screen and Mission Mode development |
| 7 | Prepared S1P: documented completed work with screenshots |
| 8 | Finished S1P; planned Sprint 2 features and requirements |

---

# Sprint 1 Metrics

| Metric | Value |
|---|---|
| Lines of code (team total) | 1,376 |
| Tests | 73 — 66 unit, 4 integration, 3 acceptance |
| Features planned / completed | 1 / 1 |
| Requirements planned / completed | 5 / 5 |
| Feature burndown | 100% |
| Requirement burndown | 100% |
