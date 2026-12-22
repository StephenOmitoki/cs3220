# Lab 8 · 5 Misery, a Minimax Game

A Streamlit game from CS3220 (Artificial Intelligence) at Northwestern Polytechnic, built with my lab partner Makan.

The counter starts at 1. Each player adds 1, 2 or 3, and whoever makes the counter reach 5 or more loses. The SmartPlayer picks its moves with minimax. Play against it yourself, or watch a RandomPlayer take it on, with a move history after each round.

## Run it locally

```
pip install -r requirements.txt
python -m streamlit run five_misery_app.py
```

## Files

- `five_misery_app.py`: the Streamlit game.
- `five_misery.py`: the game rules and the minimax player.
