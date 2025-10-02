# 5-card hand ranking + best-of-7 evaluation.

from itertools import combinations
from typing import Iterable, Tuple

Card = tuple[int, str]

# Category codes (higher is better)
# 8 SF, 7 Quads, 6 Full, 5 Flush, 4 Straight, 3 Trips, 2 TwoPair, 1 Pair, 0 High
def hand_rank_5(cards5: Iterable[Card]) -> Tuple[int, ...]:
    cards = list(cards5)
    ranks = sorted((c[0] for c in cards), reverse=True)
    suits = [c[1] for c in cards]

    # counts per rank
    counts = {}
    for r in ranks:
        counts[r] = counts.get(r, 0) + 1
    groups = sorted(((cnt, r) for r, cnt in counts.items()), reverse=True)
    counts_sorted = [g[0] for g in groups]
    ranks_by_group = [g[1] for g in groups]

    is_flush = len(set(suits)) == 1

    def straight_high(rs):
        unique = sorted(set(rs), reverse=True)
        # wheel A-5
        if {14, 5, 4, 3, 2}.issubset(unique):
            return 5
        for i in range(len(unique) - 4):
            w = unique[i:i+5]
            if w[0] - w[4] == 4:
                return w[0]
        return None

    s_hi = straight_high(ranks)

    if is_flush and s_hi:
        return (8, s_hi)
    if counts_sorted == [4, 1]:
        four = ranks_by_group[0]
        kicker = max(r for r in ranks if r != four)
        return (7, four, kicker)
    if counts_sorted == [3, 2]:
        return (6, ranks_by_group[0], ranks_by_group[1])
    if is_flush:
        return (5, *ranks)
    if s_hi:
        return (4, s_hi)
    if counts_sorted == [3, 1, 1]:
        trips = ranks_by_group[0]
        kickers = sorted([r for r in ranks if r != trips], reverse=True)
        return (3, trips, *kickers)
    if counts_sorted == [2, 2, 1]:
        p_hi, p_lo = sorted([ranks_by_group[0], ranks_by_group[1]], reverse=True)
        kicker = max(r for r in ranks if r != p_hi and r != p_lo)
        return (2, p_hi, p_lo, kicker)
    if counts_sorted == [2, 1, 1, 1]:
        pair = ranks_by_group[0]
        kickers = sorted([r for r in ranks if r != pair], reverse=True)
        return (1, pair, *kickers)
    return (0, *ranks)

def best_rank_7(cards7: Iterable[Card]) -> Tuple[int, ...]:
    best = None
    for combo in combinations(cards7, 5):
        r = hand_rank_5(combo)
        if best is None or r > best:
            best = r
    return best
