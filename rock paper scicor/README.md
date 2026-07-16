# Rock Paper Scissors Game

A simple Rock Paper Scissors game built using Python.

## Features
- User vs Computer game play
- Random computer choice
- Win / Lose / Tie detection
- Play multiple rounds

## Technologies Used
- Python 3
- `random` module

## How to Run

```bash
python index.py
```

## How to Play

1. Enter `rock`, `paper`, or `scissors` when prompted.
2. The computer selects a choice at random.
3. The result is displayed.
4. Enter `yes` to play again or any other key to exit.

## Testing

From the repository root:

```bash
pip install -r requirements.txt
pytest
```

Tests are located in `rock paper scicor/tests/test_game.py`.

python game.py