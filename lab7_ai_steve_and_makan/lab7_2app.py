# lab7_2app.py
import streamlit as st
import lab7_2 as lab


def show_board(board):
    rows = []

    for row in range(9):
        line = {"Row": lab.ROWS[row]}

        for col in range(9):
            value = board[row][col]
            text = "." if value == 0 else str(value)

            if (row, col) in lab.STARS:
                text += " *"

            line[str(col + 1)] = text

        rows.append(line)

    st.table(rows, hide_index=True)


def main():
    st.title("Lab 7.2 — Asterisk Sudoku")
    st.write("Each row, column, 3-by-3 box and the nine starred cells must contain 1–9.")
    st.caption("A dot is an empty cell. An asterisk marks a cell in the extra group.")

    if "sudoku_steps" not in st.session_state:
        solved, board, steps = lab.solve_sudoku()
        st.session_state.sudoku_solved = solved
        st.session_state.sudoku_steps = steps

    steps = st.session_state.sudoku_steps
    step = st.slider("Search step", 0, len(steps) - 1, 0)

    message, board = steps[step]
    st.write(message)
    show_board(board)

    if step == len(steps) - 1 and st.session_state.sudoku_solved:
        st.success("All 81 cells are filled.")


if __name__ == "__main__":
    main()