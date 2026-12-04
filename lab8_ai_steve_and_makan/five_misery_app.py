import random
import streamlit as st

from five_misery import other, smart_move


def new_game():
    """Reset the board and clear the previous game's moves."""
    st.session_state.counter = 1
    st.session_state.history = []
    st.session_state.winner = ""


def take_turn(player, move):
    """Apply one move, record it, and check whether the game ended."""
    old_counter = st.session_state.counter
    new_counter = old_counter + move

    st.session_state.counter = new_counter
    st.session_state.history.append(
        f"{player} adds {move}: {old_counter} → {new_counter}"
    )

    if new_counter >= 5:
        st.session_state.winner = other(player)


st.title("5 Misery")
st.write(
    "The counter starts at 1. Each player adds 1, 2, or 3. "
    "Whoever makes the counter reach 5 or more loses."
)

# Session state remembers the game when a button click reruns the page.
if "counter" not in st.session_state:
    new_game()

mode = st.radio(
    "Choose the players",
    ["Human (X) vs SmartPlayer (O)", "RandomPlayer (X) vs SmartPlayer (O)"],
    on_change=new_game
)

st.button("New game", on_click=new_game)

human_is_playing = mode == "Human (X) vs SmartPlayer (O)"
game_over = st.session_state.winner != ""

if human_is_playing:
    move = st.radio("How much will you add?", [1, 2, 3], horizontal=True)
    button_text = "Play my move"
else:
    button_text = "Play next round"

if st.button(button_text, disabled=game_over):
    # X plays first.
    if not human_is_playing:
        move = random.randint(1, 3)

    take_turn("X", move)

    # O responds only if X's move left the game running.
    if st.session_state.winner == "":
        computer_move = smart_move(st.session_state.counter)
        take_turn("O", computer_move)

    st.rerun()

st.metric("Current counter", st.session_state.counter)

if st.session_state.history:
    st.subheader("Move history")
    for line in st.session_state.history:
        st.write(line)

if st.session_state.winner:
    st.success(f"Winner: {st.session_state.winner}")