# poker_hand_evaluator.py
# Interactive Texas Hold'em win probability estimator.

from src.cards import make_card
from src.equity import simulate_equity

def main():
    print("=== Poker Hand Win Probability (Monte Carlo Texas Hold'em) ===")

    r1 = input("Enter the rank of your FIRST card (2-10, Jack, Queen, King, Ace): ").strip()
    s1 = input("Enter the suit of your FIRST card (Hearts, Diamonds, Clubs, Spades): ").strip()
    r2 = input("Enter the rank of your SECOND card (2-10, Jack, Queen, King, Ace): ").strip()
    s2 = input("Enter the suit of your SECOND card (Hearts, Diamonds, Clubs, Spades): ").strip()

    try:
        hero = [make_card(r1, s1), make_card(r2, s2)]
    except ValueError as e:
        print(f"Invalid input: {e}")
        return

    try:
        n = input("How many opponents? (default 1): ").strip()
        opponents = int(n) if n else 1

        it = input("How many simulations? (default 20000): ").strip()
        iters = int(it) if it else 20000
    except ValueError:
        print("Invalid number entered. Using defaults (1 opponent, 20000 simulations).")
        opponents, iters = 1, 20000

    win, tie, lose = simulate_equity(hero, opponents=opponents, iters=iters)

    print(f"\nEstimated results vs {opponents} opponent(s) over {iters:,} simulations:")
    print(f"Win:  {win:.2f}%")
    print(f"Tie:  {tie:.2f}%")
    print(f"Lose: {lose:.2f}%")

if __name__ == "__main__":
    main()
