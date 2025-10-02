# Command-line interface.

import argparse
from .cards import make_card
from .equity import simulate_equity

def main():
    p = argparse.ArgumentParser(description="Texas Hold'em pre-flop equity (Monte Carlo).")
    p.add_argument("--rank1", required=True, help="2-10, Jack, Queen, King, Ace")
    p.add_argument("--suit1", required=True, help="Hearts, Diamonds, Clubs, Spades")
    p.add_argument("--rank2", required=True)
    p.add_argument("--suit2", required=True)
    p.add_argument("-n", "--opponents", type=int, default=1)
    p.add_argument("-i", "--iters", type=int, default=20000)
    args = p.parse_args()

    hero = [make_card(args.rank1, args.suit1), make_card(args.rank2, args.suit2)]
    win, tie, lose = simulate_equity(hero, opponents=args.opponents, iters=args.iters)
    print(f"Win: {win:.2f}%   Tie: {tie:.2f}%   Lose: {lose:.2f}%  "
          f"(vs {args.opponents} opps, {args.iters:,} iters)")

if __name__ == "__main__":
    main()
