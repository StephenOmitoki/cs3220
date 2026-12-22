# Lab 4 · Rescue Arena

An interactive Streamlit app from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan.

A rescue robot has to reach a target inside a randomly generated 7 × 7 laboratory maze with 12 walls and 5 hidden security drones. The maze is turned into a transition model, and the robots plan their routes with search:

- **Uniform-cost search (UCS)** finds the cheapest route when moves cost different amounts (Left 2, Up 4, Right 2, Down 1).
- **Iterative deepening depth-first search (IDDFS)** finds a route by raising its depth limit one step at a time.

Each robot only learns where a drone is when it runs into one. A drone captures the robot if its power is at least twice the robot's current energy; otherwise the robot defends itself and loses 10% of its energy.

## What you can do in the app

- **Compare agents:** watch the UCS robot and the IDDFS robot run the same maze side by side, step by step or at full speed, and compare their routes, costs and encounters.
- **Pilot a robot:** steer a robot yourself with the Left, Up, Right and Down buttons.
- Change the maze seed or roll a random maze, set the starting energy (try 6 to test a capture), reveal the hidden drones and show the planned routes.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab4_app.py
```

## Files

- `lab4_app.py`: the Streamlit app, self-contained.
- `lab4_1.py`, `Lab4_2.py`: the original lab tasks (rescue robot environment, then UCS against iterative deepening).
