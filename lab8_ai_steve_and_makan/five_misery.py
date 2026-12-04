import random


# SEARCH PROBLEM
# Initial state: The counter is 1, and X plays first.
# Player function: X and O take turns. O is the SmartPlayer.
# Actions: Add 1, 2, or 3 to the counter.
# Transition: Add the chosen number, then switch players.
# Terminal test: The game ends when the counter reaches 5 or more.
# Utility for O: +1 if O wins and -1 if O loses.


def other(player):
    """Return the player who takes the next turn."""
    if player == "X":
        return "O"
    return "X"


def minimax(counter, player):
    """Return the best possible score for O from this state."""

    # 'player' is the person whose turn would come NEXT.
    # If the counter already reached 5, the previous player lost.
    if counter >= 5:
        if player == "O":
            return 1     # X made the losing move, so O won.
        return -1        # O made the losing move, so X won.

    scores = []

    # Explore all three possible moves.
    for move in (1, 2, 3):
        next_counter = counter + move
        next_player = other(player)
        score = minimax(next_counter, next_player)
        scores.append(score)

    # All scores are from O's point of view.
    if player == "O":
        return max(scores)    # O wants the highest score.
    return min(scores)        # X wants the lowest score for O.


def smart_move(counter):
    """Choose O's move using Minimax."""
    best_score = -2           # Lower than either possible score.
    best_move = 1

    for move in (1, 2, 3):
        # Imagine O makes this move. It would then be X's turn.
        score = minimax(counter + move, "X")

        if score > best_score:
            best_score = score
            best_move = move

    return best_move


def play(human):
    """Play one game. X is human or random, and O uses Minimax."""
    counter = 1
    player = "X"

    print("\nThe counter starts at 1. X plays first.")
    print("Whoever makes the counter reach 5 or more loses.\n")

    while counter < 5:
        if player == "O":
            move = smart_move(counter)

        elif human:
            choice = input("Your turn, X. Add 1, 2, or 3: ").strip()

            while choice not in ("1", "2", "3"):
                choice = input("Please enter 1, 2, or 3: ").strip()

            move = int(choice)

        else:
            move = random.randint(1, 3)

        next_counter = counter + move
        print(f"{player} adds {move}: {counter} -> {next_counter}")
        counter = next_counter

        if counter >= 5:
            print(f"{player} reached {counter} and loses.")
            print(f"Winner: {other(player)}")
            break

        player = other(player)


# This part runs when you start the terminal program.
# Streamlit can import the functions without starting a terminal game.
if __name__ == "__main__":
    print("GAME 1: RandomPlayer (X) vs SmartPlayer (O)")
    play(human=False)

    print("\nGAME 2: Human (X) vs SmartPlayer (O)")
    play(human=True)