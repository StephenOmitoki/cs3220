# Lab 5 · Pac-Man Search Lab

An interactive Streamlit app from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan.

Pac-Man starts in the top-left corner of a 10 × 10 maze and has to collect every food pellet, deal with hidden ghosts and reach the exit in the bottom-right corner. Each step is planned with an informed search, guided by a heuristic that estimates the distance left:

- **A\* with Euclidean distance**
- **A\* with Manhattan distance**
- **Iterative deepening A\* (IDA\*)** with Manhattan distance
- **Recursive best-first search (RBFS)** with Manhattan distance

## Maze rules

- Each move costs 1 performance point.
- Food doubles the current performance.
- Pac-Man wins a fight only when it is stronger than the ghost, and winning a fight costs 10% of its performance.
- Pac-Man has to collect every food pellet before finishing.

## What you can do in the app

- Pick a search and a maze seed (the same seed always builds the same maze).
- Play the run to the exit, or step through it one move at a time, and watch moves, food collected, performance and expanded nodes update.
- Show the planned route, or reveal every ghost on the board.
- Compare all four searches on the same maze in one table: status, cost, food, expanded nodes and performance.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab5_app.py
```

## Files

- `lab5_app.py`: the Streamlit app.
- `Lab5.py`: the lab solution: the four search programs, the maze builder, the Pac-Man agent and its environment.
- `src/`, `data/`: course-provided classes the lab builds on.
- `Lab5_InformedSearchStrategies_Tutorial&tasks.ipynb`: the lab tutorial and tasks.
