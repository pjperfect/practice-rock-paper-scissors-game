# Rock Paper Scissors (Python)

Simple command-line Rock–Paper–Scissors game implemented in Python.

## Description

This repository contains a small interactive Rock–Paper–Scissors game you can run from the terminal. The project includes optional ASCII art to display the choices.

## Files

- [rock_paper_scissors_game.py](rock_paper_scissors_game.py) — Main game script (play against the computer).
- [rock_paper_scissors_ascii.py](rock_paper_scissors_ascii.py) — ASCII art and helpers used by the game.

## Requirements

- Python 3.6+

## Usage

Run the game from the project root:

```bash
python3 rock_paper_scissors_game.py
```

Or on some systems:

```bash
python rock_paper_scissors_game.py
```

Follow the on-screen prompts to choose rock, paper, or scissors and play against the computer.

## Notes

- The ASCII file provides visual output and can be used or adapted separately.
- No external dependencies required.

## ASCII Art

If you'd like to copy the ASCII art used by the game, here are the definitions from `rock_paper_scissors_ascii.py`:

```text
ROCK = """
	_______
---'   ____)
	  (_____)
	  (_____)
	  (____)
---.__(___)
"""

PAPER = """
	________
---'    ____)____
		   ______)
		  _______)
		 _______)
---.__________)
"""

SCISSORS = """
	_______
---'   ____)____
		  ______)
	   __________)
	  (____)
---.__(___)
"""
```

## License

Unlicensed (feel free to add a license if you intend to share publicly).
