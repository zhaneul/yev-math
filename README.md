# Poker Game Solver

## Problem Description

Consider a modified poker game with two players that works as follows:

1.  **Setup**:
    *   Player 1 gets dealt an **Ace** with probability $p$ and a **2** with probability $(1-p)$.
    *   Player 2 gets dealt a **King** with probability 1.
    *   Each player starts with **$13.50** and antes **$0.50**.
    *   Starting state: Each player has **$13.00** in their stack, and the pot has **$1.00**.

2.  **Betting Rounds**:
    *   There are 3 betting rounds.
    *   In each round, Player 1 acts first.
    *   Player 1 is allowed to either **bet the size of the pot** or **pass** (check).
    *   If Player 1 bets, Player 2 may either **match his bet** (call) or **forfeit the round** (fold).
    *   If Player 1 doesn't bet (passes), then the two players go to the **next betting round** (or Showdown if it's the last round).
        *   *Note*: Player 2 may never initiate betting; he can only call Player 1's bet.

3.  **Outcomes**:
    *   If Player 2 folds, Player 1 wins the pot immediately.
    *   If the game reaches Showdown (after Round 3), the hands are compared:
        *   **Ace** > **King** > **2**.
        *   Winner takes the entire pot.

## Objective

Find the value of $p$ for which this is a **fair game** (Expected Value for Player 1 is 0).

## Solution Approach

The project uses a Python script (`solve_poker.py`) to solve the zero-sum game.
1.  Construct the full game tree.
2.  Enumerate all pure strategies for Player 1 (for both Ace and 2) and Player 2.
3.  Compute the payoff matrix.
4.  Use Linear Programming (`scipy.optimize.linprog`) to find the value of the game for a given $p$.
5.  Use a root-finding algorithm to find $p$ such that the Game Value is 0.

