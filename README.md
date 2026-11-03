# 🎲 Poker Hand Equity Simulator

A Monte Carlo Texas Hold'em win-probability calculator written in Python. Enter your two hole cards and the number of opponents, and the program simulates thousands of hands to estimate your win / tie / lose percentages.

## ✨ Features

- ♠ **Monte Carlo simulation**: deals random opponent hands and boards (flop, turn, river) to approximate pre-flop equity
- ♥ **7-card evaluator**: finds the best 5-card hand from 2 hole cards plus 5 community cards
- ♦ **Interactive CLI**: prompts for your hand, opponent count, and simulation count
- ♣ **Unit tested**: hand-ranking tests with pytest

## 🚀 Quick Start

```bash
git clone https://github.com/M-Scarnavack/poker-hand-equity-simulator.git
cd poker-hand-equity-simulator

python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -U pip pytest

python poker_hand_evaluator.py
```

## 🖥️ Example Run

```text
=== Poker Hand Win Probability (Monte Carlo Texas Hold'em) ===
Enter the rank of your FIRST card (2-10, Jack, Queen, King, Ace): Ace
Enter the suit of your FIRST card (Hearts, Diamonds, Clubs, Spades): Spades
Enter the rank of your SECOND card (2-10, Jack, Queen, King, Ace): King
Enter the suit of your SECOND card (Hearts, Diamonds, Clubs, Spades): Spades
How many opponents? (default 1): 1
How many simulations? (default 20000): 50000

Estimated results vs 1 opponent(s) over 50,000 simulations:
Win:  65.12%
Tie:   3.03%
Lose: 31.85%
```

## 🧪 Run Tests

```bash
pytest -q
```

## 📁 Project Structure

| Path | Purpose |
|---|---|
| `poker_hand_evaluator.py` | Interactive entry point |
| `src/cards.py` | Card and deck representation |
| `src/hand_eval.py` | 5- and 7-card hand ranking |
| `src/equity.py` | Monte Carlo equity simulation |
| `src/cli.py` | Command-line interface (`poker-equity` script) |
| `tests/` | Unit tests |
