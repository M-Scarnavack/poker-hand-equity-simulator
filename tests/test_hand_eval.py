from src.cards import make_card
from src.hand_eval import hand_rank_5

def c(r, s):
    return make_card(r, s)

def test_straight_flush_beats_quads():
    sf = [c("10","hearts"), c("Jack","hearts"), c("Queen","hearts"), c("King","hearts"), c("Ace","hearts")]
    quads = [c("9","clubs"), c("9","diamonds"), c("9","hearts"), c("9","spades"), c("Ace","clubs")]
    assert hand_rank_5(sf) > hand_rank_5(quads)

def test_pair_vs_high_card():
    pair = [c("5","hearts"), c("5","clubs"), c("9","spades"), c("3","diamonds"), c("2","clubs")]
    high = [c("Ace","hearts"), c("King","clubs"), c("9","spades"), c("3","diamonds"), c("2","clubs")]
    assert hand_rank_5(pair) > hand_rank_5(high)
