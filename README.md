# MNK Game

A simple implementation of an MNK game (generalised Tic-Tac-Toe). Players take turns to create a sequence of K pieces in any direction. The only available implementation is in portuguese.

This was the first project made for the FP (Fundamentos da Programação / Programming Fundamentals) class at IST.

## Implementation details

The board size is customizable to values within 2 ≤ M, N, ≤ 100. The maximum value of K is max(M, N).

## Difficulty settings

There are three different difficulty settings set up:

### Easy

Tries to play adjacent to its own pieces while staying close to the center.

### Normal

Leverages offense and defense, attempting to either increase its own sequence or block the player's.

### Hard

Simulates the whole game assuming both players follow the Normal strategy, playing a move that would lead to a win under this assumption.

## How to play

Each position is numbered from 1 to M * N, in your turn, simply enter the number of the respective position to play. The first player to reach a sequence of K pieces wins.

You may edit the main function to fit your intended game settings. 

## Run

To run the program:

```bash
python3 src/mnk_game.py
```

To run the tests:

Make sure you have pytest. You can install it system-wide or set up a virtual environment. For example:

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install pytest
python3 -m pytest tests/public_tests.py
python3 -m pytest tests/private_tests.py
```