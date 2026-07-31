# Tic Tac Toe

A retro terminal-styled tic-tac-toe game with multiple implementations: HTML/CSS/JavaScript web version and Python terminal version.

## Features

- Classic 3x3 tic-tac-toe gameplay
- Two-player mode (Player X vs Player O)
- Retro "WarGames" hacker terminal aesthetic
- Automatic win/draw detection
- Green terminal UI with responsive effects
- Reset/replay functionality

## Versions

### Web Version (HTML/CSS/JavaScript)

1. Open `tic-tac-toe.html` in a web browser
2. Player X goes first
3. Click empty cells to make your move
4. First player to get 3 in a row wins
5. Click "Reset Game" to play again

### Terminal Version (Python)

1. Run: `python tic_tac_toe.py`
2. Player X goes first
3. Type a number (1-9) to place your mark
4. Board layout:
   ```
   1 │ 2 │ 3
   ───┼───┼───
   4 │ 5 │ 6
   ───┼───┼───
   7 │ 8 │ 9
   ```
5. Game detects wins and draws automatically
6. Option to play again after each game

## Game Rules

- Players alternate turns (X and O)
- A player wins by getting 3 of their symbols in a line (row, column, or diagonal)
- If all 9 cells are filled with no winner, the game is a draw

## Files

- `tic-tac-toe.html` - Web version (HTML, CSS, JavaScript in one file)
- `tic_tac_toe.py` - Terminal version (Python 3)

## Technologies

**Web Version:**
- HTML5
- CSS3 (grid layout, box-shadow effects)
- Vanilla JavaScript (no frameworks)

**Terminal Version:**
- Python 3
- ANSI color codes for terminal styling

## License

MIT
