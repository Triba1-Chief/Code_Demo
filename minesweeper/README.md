# Terminal Minesweeper

From the repository root run `python -m minesweeper`. Reveal the 54 safe cells on an 8 × 8 board. Each revealed number counts adjacent mines, including diagonals.

- `r 2 3` reveals row 2, column 3.
- `f 2 3` adds or removes a flag. Remove a flag before revealing its cell.
- `q` exits.

The runner reuses the board, neighbor, flag and reveal functions from [original.py](original.py). The historical generator marks every square as occupied before placing mines and can loop indefinitely. The runner samples ten distinct locations and computes clues from those positions. Avoid calling the original play or solver routines directly.
