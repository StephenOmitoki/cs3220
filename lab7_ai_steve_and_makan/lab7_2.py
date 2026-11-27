# lab7_2.py
from copy import deepcopy
import sys


# The starting grid from Lab 6. Zero means an empty cell.
PUZZLE = [
    [0, 1, 0, 0, 0, 0, 0, 6, 0],
    [3, 0, 9, 0, 0, 0, 1, 0, 5],
    [0, 8, 0, 3, 0, 5, 0, 7, 0],
    [0, 0, 2, 0, 7, 0, 8, 0, 0],
    [0, 0, 0, 6, 0, 8, 0, 0, 0],
    [0, 0, 8, 0, 9, 0, 2, 0, 0],
    [0, 2, 0, 4, 0, 1, 0, 9, 0],
    [9, 0, 4, 0, 0, 0, 6, 0, 1],
    [0, 3, 0, 0, 0, 0, 0, 8, 0],
]

ROWS = "ABCDEFGHI"

# B5, C3, C7, E2, E5, E8, G3, G7, H5 in zero-based Python coordinates.
STARS = [
    (1, 4), (2, 2), (2, 6),
    (4, 1), (4, 4), (4, 7),
    (6, 2), (6, 6), (7, 4)
]


def can_place(board, row, col, digit):
    # Check the row and column.
    for i in range(9):
        if board[row][i] == digit or board[i][col] == digit:
            return False

    # Find the top-left corner of this cell's 3-by-3 box.
    first_row = (row // 3) * 3
    first_col = (col // 3) * 3

    for r in range(first_row, first_row + 3):
        for c in range(first_col, first_col + 3):
            if board[r][c] == digit:
                return False

    # A digit can appear only once among the nine starred cells.
    if (row, col) in STARS:
        for r, c in STARS:
            if board[r][c] == digit:
                return False

    return True


def choose_cell(board):
    # MRV chooses the empty cell with the fewest legal digits.
    best_cell = None
    best_digits = []

    for row in range(9):
        for col in range(9):
            if board[row][col] != 0:
                continue

            digits = []

            for digit in range(1, 10):
                if can_place(board, row, col, digit):
                    digits.append(digit)

            if len(digits) == 0:
                return (row, col), []

            if best_cell is None or len(digits) < len(best_digits):
                best_cell = (row, col)
                best_digits = digits

    return best_cell, best_digits


def backtrack(board, steps):
    cell, digits = choose_cell(board)

    if cell is None:
        return True

    row, col = cell
    name = ROWS[row] + str(col + 1)

    for digit in digits:
        board[row][col] = digit
        steps.append((f"Place {digit} in {name}.", deepcopy(board)))

        if backtrack(board, steps):
            return True

        # The branch failed. Restore the empty cell before trying again.
        board[row][col] = 0
        steps.append((f"Erase {digit} from {name}.", deepcopy(board)))

    return False


def solve_sudoku():
    board = deepcopy(PUZZLE)
    steps = [("Start with the 28 clues from Lab 6.", deepcopy(board))]

    solved = backtrack(board, steps)

    return solved, board, steps


def print_board(board):
    print("    1 2 3   4 5 6   7 8 9")

    for row in range(9):
        if row == 3 or row == 6:
            print("    ------+-------+------")

        line = ROWS[row] + "   "

        for col in range(9):
            if col == 3 or col == 6:
                line += "| "

            value = board[row][col]
            line += (str(value) if value != 0 else ".") + " "

        print(line)


def main():
    print("TASK 2 - ASTERISK SUDOKU")
    print("Starred cells: B5 C3 C7 E2 E5 E8 G3 G7 H5")

    print("\nStarting board")
    print_board(PUZZLE)

    solved, board, steps = solve_sudoku()

    if "--steps" in sys.argv:
        for message, state in steps:
            print(message)

    if solved:
        print("\nSolved board")
        print_board(board)
        print("Search moves:", len(steps) - 1)
    else:
        print("No solution found.")


if __name__ == "__main__":
    main()