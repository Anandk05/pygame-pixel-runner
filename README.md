# Runner

A 2D Chrome Dino-style endless runner game built with Python and `pygame-ce`, based on Clear Code's Pygame Runner YouTube tutorial with custom modifications. Jump over approaching snails and flies, track your survival score in seconds, and restart right from the game-over screen.

## Features

- Animated player running and jumping sprites with gravity physics
- Randomly spawned ground (`snail`) and aerial (`fly`) obstacles
- Live score counter measured in survival seconds
- Background music and jump sound effects
- Start and game-over screens with instant restart

## Controls

| Key / Action | Effect |
| :--- | :--- |
| `Space` | Start game, jump, or restart after collision |
| Close window | Quit game |

## Setup and run

Requires Python 3.10 or newer.

1. Clone the repository and open the project directory:
   ```bash
   git clone https://github.com/Anandk05/pygame-pixel-runner.git
   cd pygame-pixel-runner
   ```
2. Create and activate a virtual environment:
   ```powershell
   # Windows PowerShell
   python -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
   ```bash
   # macOS / Linux
   python3 -m venv .venv
   source .venv/bin/activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Start the game:
   ```bash
   python runner.py
   ```

## Project structure

- `runner.py`: Main game loop, sprite classes (`Player`, `Obstacle`), collision checks, and score display
- `graphics/`: Sky, ground, logo, player, snail, and fly sprites
- `audio/`: Jump sound (`jump.mp3`) and background music (`music.wav`)
- `font/`: `Pixeltype.ttf` display font
- `requirements.txt`: Python dependency specification

## License and asset credits

- Source code in `runner.py` is licensed under the [MIT License](LICENSE) (`Copyright (c) 2026 Anand Kumar Behera`).
- Game mechanics and base tutorial resources are based on Clear Code's Pygame Runner YouTube tutorial, with local customizations in `runner.py` and `graphics/`.
- `font/Pixeltype.ttf` is `Copyright thejman0205 2015` (built with FontStruct under the FontStruct Non-Commercial License).
- Bundled sprites and audio files in `graphics/` and `audio/` remain under their respective creators' terms.
