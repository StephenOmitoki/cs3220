# Lab 7 · Backtracking Search for CSPs

Two Streamlit apps from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan.

## Dinner accommodation (`lab7_1app.py`)

Seat five people in six chairs, where B cannot sit beside A, C or E. The app shows the constraint graph and the domains before and after AC-3, then replays backtracking search one assignment at a time with four strategies: basic, minimum remaining values (MRV), MRV with the degree heuristic, and least constraining value (LCV).

## Asterisk Sudoku (`lab7_2app.py`)

Every row, column and 3-by-3 box, plus the nine starred cells, must hold 1 to 9. Backtracking search with MRV solves the puzzle, and a slider replays the search step by step.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab7_1app.py
python -m streamlit run lab7_2app.py
```

## Files

- `lab7_1app.py`, `lab7_2app.py`: the two Streamlit apps.
- `lab7_1.py`, `lab7_2.py`: the two lab tasks.
