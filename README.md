🎲 Poker Hand Equity Simulator

Monte Carlo Texas Hold’em win probability calculator built in Python.
Enter your dealt cards and number of opponents, and the program simulates thousands of games to estimate your win / tie / lose %.

✨ Features

♠ Monte Carlo Simulation – simulates random flops/turns/rivers to approximate real pre-flop equity.

♥ 7-Card Evaluator – determines best 5-card hand from 2 hole + 5 community cards.

♦ Interactive CLI – program prompts you for your hand and opponent count directly in the terminal.

♣ Unit Tested – includes tests for hand evaluation and probability calculations.

🚀 Quick Start

Clone the repo:

git clone https://github.com/YOUR-USERNAME/poker-hand-equity-simulator.git
cd poker-hand-equity-simulator


Create a virtual environment & install pytest (for tests):

python -m venv .venv
source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -U pip pytest


Run the simulator:

python poker_hand_evaluator.py

🖥️ Example Run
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

🧪 Run Tests
pytest -q

