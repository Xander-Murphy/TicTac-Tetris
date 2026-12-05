# TicTac Tetris

TicTac Tetris is our ASE 420 team project: a bare-bones Tetris game refactored into clean object-oriented Python and extended with missions, challenges and a full test suite.

- **Website:** https://xander-murphy.github.io/TicTac-Tetris/
- **Canvas team page:** [TicTac Tetris - Team Project](https://nku.instructure.com/courses/91834/pages/tictac-tetris-team-project)
- **Sprint 1 demo video:** [YouTube](https://youtu.be/5o_v7tIgjuc)

![TicTac Tetris start screen](docs/images/start.png)

## Team

| Member | Role |
|---|---|
| **Xander Murphy** | Architecture, design and refactoring |
| **Joseph Gallucci** | Mission Mode and Quality of Life |
| **Tanner Andrews** | UI Overhaul and Challenges |

## Features

| Feature | Status |
|---|---|
| **Mission Mode:** four missions; clear the red goal row to win | Complete |
| **Challenges:** the New Pieces challenge with six new shapes and a x2 score multiplier | Complete |
| **Quality of Life:** quick drop, next-piece preview, high score saved between sessions | Complete |
| **UI Overhaul:** start, mission and challenge menus; clearer game screen | Final art in progress |

## Setup

### Requirements

- [Python](https://www.python.org/downloads/) 3.13 or newer
- [uv](https://docs.astral.sh/uv/getting-started/installation/)

Dependencies are listed in [`pyproject.toml`](pyproject.toml): [pygame-ce](https://pyga.me/) to run the game, and [pytest](https://docs.pytest.org/) (a dev dependency) to run the tests. `uv sync` installs both.

### Install and run

```bash
git clone https://github.com/Xander-Murphy/TicTac-Tetris.git
cd TicTac-Tetris
uv sync
uv run src/main.py
```

Run the game from the project folder: it loads images from `src/assets` and saves the high score to `score.txt` there.

### Controls

| Key | Action |
|---|---|
| ← / → | Move the piece |
| ↑ | Rotate |
| ↓ (hold) | Drop faster |
| Space | Quick drop |
| R / M / Q | On the game-over screen: restart, main menu, quit |

## Tests

```bash
uv run pytest                    # all 220 tests
uv run pytest tests/unit         # or one type at a time
```

| Type | Folder | Tests |
|---|---|---|
| Unit | [`tests/unit`](tests/unit) | 181 |
| Integration | [`tests/integration`](tests/integration) | 13 |
| Acceptance | [`tests/acceptance`](tests/acceptance) | 9 |
| Regression | [`tests/regression`](tests/regression) | 17 |

## Code

- [`src/main.py`](src/main.py): starts the game
- [`src/elements/gameLogic`](src/elements/gameLogic): game rules, board and pieces (no pygame)
- [`src/elements/scenes`](src/elements/scenes): screens, including `GameScene`, which runs every game mode
- [`src/elements/UI`](src/elements/UI): drawing, input and menus
- [`src/elements/missionData`](src/elements/missionData): mission layouts

See the [Architecture & Design Document](docs/Architecture.md) for how it fits together.

## Documents

Every document is written in [Marp](https://marp.app/) Markdown and exported to PDF.

| Document | Markdown | PDF |
|---|---|---|
| User Manual | [UserManual.md](docs/UserManual.md) | [PDF](docs/UserManual.pdf) |
| Architecture & Design Document | [Architecture.md](docs/Architecture.md) | [PDF](docs/Architecture.pdf) |
| Project Plan Presentation (PPP) | [PPP.md](docs/presentations/PPP.md) | [PDF](docs/presentations/PPP.pdf) |
| Sprint 1 Presentation (S1P) | [S1P.md](docs/presentations/S1P.md) | [PDF](docs/presentations/S1P.pdf) |
| Final Presentation (FP) | [FP.md](docs/presentations/FP.md) | [PDF](docs/presentations/FP.pdf) |
| Sprint 1 Retrospective (S1R) | [S1R.md](docs/retrospectives/S1R.md) | [PDF](docs/retrospectives/S1R.pdf) |
| Sprint 2 Retrospective (S2R) | [S2R.md](docs/retrospectives/S2R.md) | [PDF](docs/retrospectives/S2R.pdf) |
| Team Rules | [TeamRules.md](docs/TeamRules.md) | |
| Weekly reports | [docs/weekly-reports](docs/weekly-reports) | |

To rebuild a PDF after editing its Markdown (needs [Node.js](https://nodejs.org/)):

```bash
npx @marp-team/marp-cli --pdf --allow-local-files docs/UserManual.md
```

## Website

The [project website](https://xander-murphy.github.io/TicTac-Tetris/) is served by GitHub Pages from the [`docs`](docs) folder on `main`. Its page is [`docs/index.html`](docs/index.html).
