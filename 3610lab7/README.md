# Lab 7: Creational design patterns (CS3610)

Three tasks, each built around one creational pattern.

- `task1_zoo.py`, Factory Method: every zoo shares the same `tour()`, and each zoo overrides `create_animals()` to decide which animals appear. Toronto and Calgary each have their own itinerary.
- `task2_food.py`, Abstract Factory: a vegetarian and a non-vegetarian factory each create a matching family of burger, pizza and noodles. The non-vegetarian factory adds a cutlet.
- `task3_customer.py`, Builder: a director assembles a `Customer` from either a seven-field web form or a four-field mobile form, and rejects a customer with a required field missing.

`lab7_app.py` is a Streamlit page with a tab for each task. It imports the classes from the task files unchanged.

## Run locally

```
pip install -r requirements.txt
streamlit run lab7_app.py
```

Each task file also runs on its own in the console, for example `python task1_zoo.py`.
