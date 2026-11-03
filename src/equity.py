# src/equity.py
import random
from typing import List, Tuple, Optional
from .cards import deck, Card
from .hand_eval import best_rank_7

def simulate_equity(
    hero: List[Card],
    opponents: int = 1,
    iters: int = 20000,
    seed: Optional[int] = None,
) -> Tuple[float, float, float]:
    """
    Monte Carlo pre-flop equity vs N opponents.
    Returns (win%, tie%, lose%).
    """
    if seed is not None:
        random.seed(seed)

    wins = 0
    ties = 0
    losses = 0

    for _ in range(iters):
        d = deck()
        # remove hero cards
        d.remove(hero[0])
        d.remove(hero[1])
        random.shuffle(d)

        # deal opponents
        opp_hands = []
        i = 0
        for _ in range(opponents):
            opp_hands.append([d[i], d[i+1]])
            i += 2

        # deal community
        board = d[i:i+5]

        hero_rank = best_rank_7(hero + board)
        opp_ranks = [best_rank_7(h + board) for h in opp_hands]

        better = sum(1 for r in opp_ranks if r > hero_rank)
        equal  = sum(1 for r in opp_ranks if r == hero_rank)

        if better == 0 and equal == 0:
            wins += 1
        elif better == 0 and equal > 0:
            ties += 1
        else:
            losses += 1

    total = float(wins + ties + losses) or 1.0
    win_pct  = wins / total * 100.0
    tie_pct  = ties / total * 100.0
    lose_pct = losses / total * 100.0
    return (win_pct, tie_pct, lose_pct)   # <- make sure this line exists and is not indented inside the loop
