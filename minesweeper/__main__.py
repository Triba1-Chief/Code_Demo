"""Terminal runner using the archived exercise's board and reveal helpers."""
from random import sample

from .original import flag, get_neighbour_positions, init_board, print_board, reveal


def make_board(rows, cols, mines):
    if rows < 1 or cols < 1 or not 0 <= mines < rows * cols:
        raise ValueError("Leave at least one safe cell.")
    board = init_board(rows, cols, 0)
    for cell in sample(range(rows * cols), mines):
        row, col = divmod(cell, cols)
        board[row][col] = -1
        for r, c in get_neighbour_positions(board, row, col):
            if board[r][c] != -1:
                board[r][c] += 1
    return board


def main():
    rows, cols, mines = 8, 8, 10
    hidden = make_board(rows, cols, mines)
    visible = init_board(rows, cols, "?")
    remaining = rows * cols - mines
    print("10 mines. Rows and columns run from 1 to 8.")
    while remaining:
        print_board(visible)
        command = input("Reveal (r 1 2), flag (f 1 2), or quit (q): ").lower().split()
        if command == ["q"]:
            return
        try:
            action, row, col = command
            r, c = int(row) - 1, int(col) - 1
            if action not in ("f", "r") or not (0 <= r < rows and 0 <= c < cols):
                raise ValueError
        except ValueError:
            print("Use r or f followed by two numbers from 1 to 8.")
            continue
        if action == "f":
            flag(visible, r, c)
        elif visible[r][c] == "?":
            if hidden[r][c] == -1:
                print("You hit a mine.")
                return
            reveal(hidden, visible, r, c)
            remaining -= 1
    print_board(visible)
    print("All safe cells revealed!")


if __name__ == "__main__":
    main()
