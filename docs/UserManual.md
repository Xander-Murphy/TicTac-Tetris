---
marp: true
paginate: true
html: true
---

# TicTac Tetris — User Manual

**ASE 420** · Xander Murphy, Joseph Gallucci, Tanner Andrews

A Tetris game with an endless mode, four missions, and a "New Pieces" challenge.

---

# Contents

1. Requirements
2. Installing
3. Running the game
4. Menus
5. Controls
6. Game modes
7. Scoring and high scores
8. Running the tests
9. Troubleshooting

---

# 1. Requirements

- **Python 3.13** or newer
- **uv**, the Python project manager — [install guide](https://docs.astral.sh/uv/getting-started/installation/)
- **pygame-ce** — installed for you by uv in the next step

Works on Windows, macOS and Linux.

---

# 2. Installing

Clone the repository and install the dependencies:

```bash
git clone https://github.com/Xander-Murphy/TicTac-Tetris.git
cd TicTac-Tetris
uv sync
```

`uv sync` creates a virtual environment and installs everything listed in `pyproject.toml` (pygame-ce, plus pytest for development).

---

# 3. Running the game

From the project folder:

```bash
uv run src/main.py
```

Always run it from the project folder: the game loads its images from `src/assets` and saves your high score to `score.txt` in the folder you run it from.

---

# 4. Menus

![bg right:45% contain](images/start.png)

The start screen has four buttons. Click one with the mouse:

- **Start** — play endless mode
- **Challenge** — choose a challenge
- **Mission** — choose a mission
- **Quit** — close the game

The **Back** button on the challenge and mission menus returns to the start screen.

---

# 4. Menus — missions and challenges

![w:420](images/mission-select.png) ![w:420](images/challenge-select.png)

Click a mission or challenge name to start playing it.

---

# 5. Controls

| Key | While playing | On the game-over screen |
|---|---|---|
| ← / → | Move the piece left / right | — |
| ↑ | Rotate the piece | — |
| ↓ (hold) | Drop faster (soft drop) | — |
| Space | Drop straight down (quick drop) | — |
| R | — | Restart the same mode |
| M | — | Back to the main menu |
| Q | — | Quit the game |

---

# 6. Game modes — Endless

![bg right:40% contain](images/endless.png)

Classic Tetris. Pieces fall twice a second; place them to complete rows, which clear and score points.

The game ends when a new piece has no room to appear at the top.

The **Next Piece** box shows what's coming.

---

<style scoped>
p, td, th { font-size: 22px; }
</style>

# 6. Game modes — Missions

![bg right:35% contain](images/mission-valley.png)

Each mission starts with blocks already on the board. **Clear the row outlined in red** to complete the mission.

| Mission | What to expect |
|---|---|
| Mission 1 | A low, uneven stack with a few holes |
| Hard Mission | A tall, solid stack with narrow wells — made for I-pieces |
| The Valley | A narrowing pit to fill from the bottom |
| Pillars | Three 2-wide wells between four pillars |

Press **R** after a mission ends to replay the same one.

---

# 6. Game modes — New Pieces challenge

![bg right:40% contain](images/challenge.png)

The normal seven pieces plus **six new shapes**: corners, a cap, a T, a P and stairs.

Because it's harder, every line you clear is worth **double points** — the score box shows **Multiplier: x2**.

---

# 7. Scoring and high scores

Clearing lines with one piece scores **(lines cleared)²**:

| Lines at once | Points | In the challenge (x2) |
|---|---|---|
| 1 | 1 | 2 |
| 2 | 4 | 8 |
| 3 | 9 | 18 |
| 4 | 16 | 32 |

Your **high score** is saved to `score.txt` when a game ends and loaded the next time you start the game. Delete `score.txt` to reset it. All modes share one high score.

---

# 8. Running the tests

```bash
uv run pytest
```

Run one kind of test by naming its folder:

```bash
uv run pytest tests/unit
uv run pytest tests/integration
uv run pytest tests/acceptance
uv run pytest tests/regression
```

---

# 9. Troubleshooting

| Problem | Fix |
|---|---|
| `uv: command not found` | Install uv, then open a new terminal |
| `No module named pygame` | Run `uv sync`, and start the game with `uv run` |
| `FileNotFoundError` for an image | Run the game from the project folder, not from `src` |
| High score is wrong | Delete `score.txt` in the project folder |
| `pytest` not found | Run `uv sync` (pytest is a dev dependency) |
