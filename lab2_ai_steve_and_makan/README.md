# Lab 2 · Simple Intelligent Agents

A Streamlit app from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan. Three tabs run three simple reflex agents and show what each one did:

- **Task 1, Reflex Delivery Agent:** searches the company and delivers the right item to each recipient.
- **Task 2, Reflex Cat-Agent:** moves through a three-room cat-friendly house and reacts to what it finds (milk: drink, sausage: eat, mouse: catch, empty room: go ahead).
- **Task 3, Cat-Agent vs Mouse-Agent:** the cat and a mouse share the house.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run lab2app.py
```

## Files

- `lab2app.py`: the Streamlit app. Each tab runs one task script and shows its output.
- `lab2task1.py`, `lab2task2.py`, `lab2task3.py`: the three agent tasks.
