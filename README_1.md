# 🎮 PyArcade Hub

A single Python (Pygame) project featuring two classic games — **Bubble Shooter** and **Snake** — playable through a unified Main Menu, Settings, and Game Selection system.

## 📖 Description

**PyArcade Hub** is a multi-game arcade platform where the user first lands on a Main Menu, can customize Settings (sound, volume, difficulty), or hit Start to choose between two playable games.

The project is built with a clean **state-machine architecture** — Menu, Settings, Game Selection, and each game live in their own module, making the code easy to maintain and simple to extend with new games later.

### Key Features

- **Main Menu** — Start, Settings, and Quit options
- **Settings System** — Sound ON/OFF, Volume control, Difficulty (Easy/Normal/Hard)
- **Game Selection Screen** — pick between Bubble Shooter and Snake
- **Snake Game** — classic snake gameplay with score tracking, difficulty-based speed, game over and restart flow
- **Bubble Shooter** — aim-and-shoot mechanics, color-matching (pop clusters of 3+), floating bubble physics, win/lose conditions
- **Reusable UI Components** — a shared Button class powering consistent hover/click interactions across all menus
- **Difficulty Integration** — the difficulty chosen in Settings affects both games

## 🗂️ Project Structure

```
game_hub/
├── main.py            # Entry point — state machine (menu ↔ games)
├── menu.py            # MainMenu, SettingsMenu, GameSelectMenu, Button class
├── settings.py        # Manages sound/volume/difficulty settings
├── snake_game.py       # Full Snake game logic and rendering
└── bubble_shooter.py   # Full Bubble Shooter game logic and rendering
```

## ⚙️ Installation & Running

```bash
pip install pygame
python main.py
```

## 🎮 Controls

| Game | Controls |
|---|---|
| Snake | Arrow Keys / WASD — move, R — restart, ESC — back to menu |
| Bubble Shooter | Mouse Move — aim, Left Click — shoot, R — restart, ESC — back to menu |

## 🛠️ Tech Stack

- **Python 3**
- **Pygame** — rendering, event handling, game loop

## 🚀 Possible Future Additions

- Actual sound effects and background music (settings toggle already exists, audio engine not wired up yet)
- High score save system (local file/JSON)
- More games (Tetris, Tower Defense, etc.) — the architecture is already built to scale
