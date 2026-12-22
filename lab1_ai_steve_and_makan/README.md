# Lab 1: Game of Thrones graphs (CS3220)

Two Streamlit apps that turn Game of Thrones data into interactive network graphs with PyVis.

- `lab1app1.py`, Kings battle graph: reads `data/game-of-thrones-battles.csv`, keeps the battles with known army sizes, and draws a directed graph of attacking and defending kings. Each edge's thickness is the number of battles between two kings, and its tooltip lists them. Node size and colour show how many enemies each king attacked.
- `lab1app2.py`, Houses graph: reads `data/game-of-thrones-characters-groups.json` into `Dynasty` and `GameOfThronesGraph` classes. Three tabs show each house's strength as a bar chart, the members of every house, and a graph linking each character to their house.

## Run locally

```
pip install -r requirements.txt
streamlit run lab1app1.py
streamlit run lab1app2.py
```
