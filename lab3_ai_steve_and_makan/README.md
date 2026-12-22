# Lab 3 · Problem-Solving Agents: Treasure Maze

A Streamlit app from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan.

An agent plans its way through a maze with breadth-first search, using the actions advance, turn left and turn right. The maze is drawn as an interactive graph: S is the start, F is the finish, gold cells are treasures and orange cells are already visited. Three tabs show three versions of the agent:

- **Basic:** reach the finish.
- **Treasure collection:** pick up every treasure on the way.
- **Specific treasure:** find the one treasure you choose.

Step through the plan one action at a time, run it to the end, or build a new maze with new treasures, while the app shows the agent's position, heading, performance and remaining plan.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab3app_maze.py
```

## Files

- `lab3app_maze.py`: the Streamlit app.
- `src/`, `data/`: the agent, environment and problem classes and the maze data.
- `lab3app_navExample.py`: the course's Romania map navigation example.
- `Lab3_ProblemSolvingAgents_UninformedSearch_Tutorial&tasks.ipynb`: the lab tutorial and tasks.
