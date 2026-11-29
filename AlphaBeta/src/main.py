
from alphabeta import TicTacToe, alpha_beta_value, get_children
import time


def best_move(state, pruning=True, ordering=False):
    children = get_children(state, ordering)

    best_child = None
    best_score = -2 if state.is_max_node() else 2

    for child in children:
        score = alpha_beta_value(child, pruning, ordering)

        if state.is_max_node() and score > best_score:
            best_score = score
            best_child = child

        elif not state.is_max_node() and score < best_score:
            best_score = score
            best_child = child

    return best_child


def show_result(state):
    if state.value() == 1:
        print("X wins!")
    elif state.value() == -1:
        print("O wins!")
    else:
        print("The game ends in a draw!")


def play(state, pruning=True, ordering=False):
    print(state)

    while not state.is_end_state():
        player = "X" if state.is_max_node() else "O"
        print(f"{player}'s turn")

        child = best_move(state, pruning, ordering)

        for i in range(9):
            if state.state[i] != child.state[i]:
                row = i // 3 + 1
                column = i % 3 + 1
                print(f"Optimal move: Row {row}, Column {column}")

        state = child
        print(state)

    show_result(state)


def compare_algorithms(state):
    algorithms = [
        ("Minimax", False, False),
        ("Alpha-Beta", True, False),
        ("Alpha-Beta with Ordering", True, True)
    ]

    baseline = 0

    print("\nCurrent Board:")
    print(state)

    print("Algorithm Performance Comparison\n")

    print(f"{'Algorithm':<28}{'Value':<8}{'Calls':<12}"
          f"{'Time (s)':<14}{'Reduction'}")

    for name, pruning, ordering in algorithms:
        stats = {"calls": 0}

        start = time.perf_counter()

        score = alpha_beta_value(
            state, pruning, ordering, stats
        )

        elapsed = time.perf_counter() - start

        calls = stats["calls"]

        if not pruning:
            baseline = calls

        reduction = (1 - calls / baseline) * 100

        print(f"{name:<28}{score:<8}{calls:<12,}"
              f"{elapsed:<14.6f}{reduction:.2f}%")


def human_vs_ai(pruning=True, ordering=False):
    state = TicTacToe("?????????", True)

    print("\nYou are X. The AI is O.")

    print("Board positions:")
    print("|1|2|3|")
    print("|4|5|6|")
    print("|7|8|9|")

    while not state.is_end_state():
        print(state)

        if state.is_max_node():
            move = input("Choose a position (1-9): ")

            if move not in "123456789" or len(move) != 1:
                print("Choose a number from 1 to 9.")
                continue

            position = int(move) - 1

            if state.state[position] != "?":
                print("That position is already occupied.")
                continue

            new_state = (
                state.state[:position]
                + "x"
                + state.state[position + 1:]
            )

            state = TicTacToe(new_state, False)

        else:
            print("AI's turn")
            state = best_move(state, pruning, ordering)

    print(state)
    show_result(state)


def main():
    while True:
        print("\nTic-Tac-Toe AI Research")
        print("1. Watch AI vs AI")
        print("2. Play against Minimax AI")
        print("3. Play against Alpha-Beta AI")
        print("4. Play against Ordered Alpha-Beta AI")
        print("5. Compare Algorithm Performance")
        print("6. Exit")

        choice = input("\nSelect an option: ")

        if choice == "1":
            play(TicTacToe("?????????", True))

        elif choice == "2":
            human_vs_ai(False, False)

        elif choice == "3":
            human_vs_ai(True, False)

        elif choice == "4":
            human_vs_ai(True, True)

        elif choice == "5":
            compare_algorithms(TicTacToe("?????????", True))

        elif choice == "6":
            print("Exiting program.")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
