---
marp: true
paginate: true
html: true
style: |
  table { font-size: 22px; }
---

# Sprint 2 Retrospective (S2R)
## TicTac Tetris

**ASE 420** · Xander Murphy, Joseph Gallucci, Tanner Andrews

Sprint 2: Weeks 9–15

---

# Sprint 2 Goals

- Implement Challenges
- Finish the UI
- Finish Mission Mode

**Planned:** 3 features, 6 requirements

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
- **UI style isn't finished** — buttons and the logo are still placeholder art
- **Wall kicks were dropped** from Quality of Life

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

# Weekly Progress

| Week | Work |
|---|---|
| 9 | Re-evaluated Sprint 2 goals and prepared the team |
| 10 | Started Sprint 2 work on the UI and Mission Mode branches |
| 11 | Continued the UI overhaul and Mission Mode features |
| 12 | Merged UI and Mission Mode (PR #5); fixed the crash, piece colors and mission mode; tests rebuilt to 169 passing |
| 14 | New menus, New Pieces challenge and next-piece preview (PR #6); Hard Mission restart fix (PR #7) |
| 15 | One `GameScene` for all modes, x2 challenge multiplier, two new missions, high score loading (PR #8), regression tests, documents and website |

---

# Sprint 2 Metrics

| Metric | Value |
|---|---|
| Lines of code | 3,642 — 1,508 source, 2,134 tests |
| Tests | 220 — 181 unit, 13 integration, 9 acceptance, 17 regression |
| Features planned / completed | 3 / 2 (Mission Mode, Challenges) |
| Requirements planned / completed | 6 / 5 |
| Feature burndown | 67% |
| Requirement burndown | 83% |

---

# Overall Project Status

| Feature | Requirements done | Status |
|---|---|---|
| Mission Mode | 3 / 3 | Complete |
| Challenges | 3 / 3 | Complete |
| Quality of Life | 2 / 2 (wall kicks dropped) | Complete |
| UI Overhaul | 2 / 3 (style design remaining) | In progress |
| **Total** | **10 / 11 (91%)** | **3 / 4 features (75%)** |
