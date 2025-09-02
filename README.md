
# Chic Snake Game

A modern and minimalist implementation of the classic Snake game, built with Python and Pygame.

This project was developed iteratively, adding features and complete UI overhauls to transform a basic terminal game into a polished, "chic and clean" desktop application.

## Features

- **Chic & Clean UI:** A modern, minimalist dark-mode aesthetic with a slate background, a clean white snake, and a vibrant cyan accent color.
- **Main Menu:** A full main menu with a fade-in title and clickable buttons for starting or quitting the game.
- **Wraparound Gameplay:** The snake doesn't die on the borders; it wraps around to the opposite side of the screen for continuous play.
- **Dynamic Speed:** The snake's speed starts slow and increases every 3 dots eaten, providing a progressive challenge.
- **Polished Graphics:**
  - The snake is rendered as sleek, connected, rounded rectangles.
  - The food is a glowing, pulsing cyan dot.
- **Live Stats Panel:** The UI features a dedicated side panel that displays:
  - Current Score
  - Speed Level
  - Dots/Min calculation for performance tracking.

## How to Run

This game is built with Python and requires the `pygame` library.

### 1. Prerequisites

Make sure you have Python 3 installed on your system.

### 2. Installation

Install the `pygame` library using pip:

```bash
# For macOS / Linux
pip3 install pygame

# For Windows
pip install pygame
```

### 3. Running the Game

Once the dependency is installed, you can run the game from your terminal:

```bash
python3 snake_game.py
```
