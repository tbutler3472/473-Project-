
# COSC 473 - Tic-Tac-Toe AI

## Overview

This project implements a Tic-Tac-Toe AI using Minimax,
alpha-beta pruning, and alpha-beta pruning with move ordering.
The goal is to compare search efficiency while maintaining
optimal decision-making.

## Features

- Minimax and alpha-beta pruning
- Move ordering optimization
- Human vs. AI and AI vs. AI gameplay
- Interactive terminal menu
- Graphical interface using Tkinter
- Algorithm performance comparison
- 15 automated tests

## Performance Results

Results from an empty Tic-Tac-Toe board:

| Algorithm | Recursive Calls | Time (s) | Call Reduction |
|---|---:|---:|---:|
| Minimax | 549,946 | 5.345352 | 0.00% |
| Alpha-Beta | 18,297 | 0.226602 | 96.67% |
| Ordered Alpha-Beta | 7,275 | 0.097684 | 98.68% |

All three algorithms returned the same game value of 0 (draw).
Execution times may vary by computer.

## Requirements

- Python 3
- Tkinter

## Running the Program

Run these commands from the AlphaBeta folder.

Terminal application:

    python src/main.py

Graphical interface:

    python src/gui.py

Automated tests:

    python -m unittest discover -s test -v

## Testing

All 15 automated tests passed successfully.


