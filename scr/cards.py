# Card helpers: ranks/suits, parsing, and deck construction.

RANK_STR_TO_VAL = {
    "2": 2, "3": 3, "4": 4, "5": 5, "6": 6, "7": 7, "8": 8, "9": 9,
    "10": 10, "jack": 11, "queen": 12, "king": 13, "ace": 14,
}
VAL_TO_RANK_STR = {v: k for k, v in RANK_STR_TO_VAL.items()}

SUITS = {"hearts": "H", "diamonds": "D", "clubs": "C", "spades": "S"}
SUIT_CHARS = "HDCS"

Card = tuple[int, str]  # (rank_value, suit_char)

def _norm_rank(s: str) -> str:
    s = s.strip().lower()
    if s in RANK_STR_TO_VAL:
        return s
    raise ValueError(f"Invalid rank: {s}")

def _norm_suit(s: str) -> str:
    s = s.strip().lower()
    if s in SUITS:
        return s
    raise ValueError(f"Invalid suit: {s}")

def make_card(rank: str, suit: str) -> Card:
    """Create a card tuple (value, suit_char) from human text."""
    return (RANK_STR_TO_VAL[_norm_rank(rank)], SUITS[_norm_suit(suit)])

def deck() -> list[Card]:
    """Standard 52-card deck as [(value, suit_char), ...]."""
    return [(r, s) for r in range(2, 15) for s in SUIT_CHARS]
