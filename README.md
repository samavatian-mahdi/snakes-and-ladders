# Snakes and Ladders

A desktop implementation of the classic Snakes and Ladders board game, developed with Python and Pygame.

Play with friends and family, roll the dice, climb ladders, avoid snakes, and race to reach the final square!

![Gameplay](screenshots/gameplay.png)

## Features

- Local multiplayer for 2 to 4 players
- Custom player names
- Classic 10 × 10 game board
- Randomized board colors
- Color-coded player tokens
- Animated dice rolling
- Smooth player movement
- Animated snake and ladder transitions
- Current player highlighting
- Recent move history
- Final player rankings
- Play again without restarting the application

## Screenshots

### Player Setup

Choose the number of players and customize their names.

![Player Setup](screenshots/menu.png)

### Gameplay

Roll the dice, climb ladders, slide down snakes, and follow recent moves.

![Gameplay](screenshots/gameplay.png)

### Winning a Game

Players who reach square 100 finish the game while the remaining players continue competing.

![Winner](screenshots/winner.png)

### Final Rankings

View the final player rankings and start a new game.

![Final Rankings](screenshots/ranking.png)

## Requirements

- Python 3
- Pygame 2.6.1

Developed using Python 3.11 and Pygame 2.6.1.

## Installation

Clone the repository:

```bash
git clone https://github.com/samavatian-mahdi/snakes-and-ladders.git
```

Navigate to the project directory:

```bash
cd snakes-and-ladders
```

Install the required dependencies:

```bash
python -m pip install -r requirements.txt
```

## How to Run

Run the following command:

```bash
python main.py
```

On systems where Python 3 is available as `python3`, use:

```bash
python3 main.py
```

## Game Rules

1. Select 2 to 4 players and start the game.
2. Players take turns rolling the dice.
3. Each player moves forward according to the dice value.
4. Landing at the bottom of a ladder moves the player to its top.
5. Landing on a snake's head moves the player down to its tail.
6. Multiple players can occupy the same square.
7. Rolling a six does not grant an extra turn.
8. An exact dice roll is required to reach square 100.
9. The remaining players continue playing until the final rankings are determined.

## Project Structure

```text
snakes-and-ladders/
├── main.py
├── win_cup.png
├── requirements.txt
├── README.md
├── LICENSE
├── .gitignore
└── screenshots/
    ├── menu.png
    ├── gameplay.png
    ├── winner.png
    └── ranking.png
```

## Technologies

- Python
- Pygame

The game board, snakes, ladders, dice, player tokens, and user interface are drawn programmatically using Pygame.

## Version

**v1.0.0**

## License

This project's original source code is licensed under the MIT License.
See the [LICENSE](LICENSE) file for details.

Third-party assets and trademarks remain subject to their respective terms.

## Author

**M.Mahdi Samavatian**

GitHub: [samavatian-mahdi](https://github.com/samavatian-mahdi)