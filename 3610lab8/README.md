# Lab 8: Structural design patterns (CS3610)

Four tasks, each built around one structural pattern.

- `task1_adapter.py`, Adapter: a tax calculator (CSV), an accounting module (XML) and a credit service (JSON) are each wrapped so a forecasting module can read them all through one `get_json()` method.
- `task2_bridge.py`, Bridge: salaried, hourly and contract employees each calculate their own pay, and hand payment to a bank transfer, cheque or digital wallet processor made by a factory.
- `task3_composite.py`, Composite: employees and departments share one interface, so a total salary or a task assignment works the same for one person, a team or the whole company.
- `task4_facade.py`, Facade: one facade buys a ticket through the catalog, inventory and payment systems, and another checks a ticket in through inventory, validation and notification.

`lab8_app.py` is a Streamlit page with a tab for each task. It imports the classes from the task files unchanged.

## Run locally

```
pip install -r requirements.txt
streamlit run lab8_app.py
```

Each task file also runs on its own in the console, for example `python task4_facade.py`.
