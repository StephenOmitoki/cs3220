# Lab 6 · Constraint Propagation

Two Streamlit apps from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan. Both set up a constraint satisfaction problem and run AC-3 to remove values that can't be part of a solution, then show the domains before and after.

## Vancouver Tour Lab (`lab6_1app.py`)

Seven attractions have to fit into seven days, and no two attractions can share a day. Granville Island is fixed to Tuesday and Capilano Suspension Bridge to Wednesday. Run AC-3 to see which days are left for each attraction, with the constraint graph before and after and the number of constraint checks.

## Asterisk Sudoku Lab (`lab6_2app.py`)

Every row, column and 3-by-3 box, plus the nine asterisk cells, must hold 1 to 9. Run AC-3 to see which cells it can fill in by itself, then look at the board, the constraint graph and each cell's domain.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab6_1app.py
python -m streamlit run lab6_2app.py
```

## Files

- `lab6_1app.py`, `lab6_2app.py`: the two Streamlit apps.
- `Lab6_1.py`, `Lab6_2py.py`: the two lab tasks.
- `src/`, `data/`, `imgs/`: course-provided classes and images.
- `L6SimpleSudoku_example*.py`: the course's Sudoku examples.
- `Lab6_CSP_ConstraintsPropagation_Tutorial&tasks.ipynb`: the lab tutorial and tasks.
