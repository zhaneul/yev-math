# Modified Poker Game Solution

## Problem Analysis

**Parameters:**
- **Initial Stack:** $13.50
- **Ante:** $0.50
- **Starting Stack (after ante):** $13.00
- **Starting Pot:** $1.00 ($0.50 + $0.50)
- **Rounds:** 3 Betting Rounds
- **Bet Structure:** Pot-Limit (Bet size = Current Pot).
- **Cards:**
  - Player 1: Ace (prob $p$) or 2 (prob $1-p$).
  - Player 2: King (prob 1).
- **Showdown:** Ace > King > 2.

**Game Tree & Rules:**
- P1 acts first. Can Bet (Pot Size) or Check/Pass.
- If P1 Bets: P2 can Call or Fold.
  - Call: Pot increases, go to next round/showdown.
  - Fold: P1 wins current pot immediately.
- If P1 Checks: Go to next round/showdown with same pot.

## Derivation

We seek $p$ such that the Expected Value (EV) of the game for Player 1 is 0.

### 1. Player 1 Strategy with Ace
Player 1 with an Ace wins at showdown. P1 wants to maximize the pot.
The maximum pot is achieved by betting at every round ($1 \to 3 \to 9 \to 27$).
Checking at any point reduces the final pot size (e.g., Check R1 $\to$ Bet R2 (1) $\to$ Bet R3 (3) $\to$ Pot 9).
Thus, P1(Ace) has a dominant strategy to **Bet** at every opportunity.
(Note: P1(Ace) might check to trap if P2 would bet, but P2 is not allowed to initiate betting. So checking just loses value).

### 2. Player 1 Strategy with 2 (Bluff)
P1 with a 2 loses at showdown. P1 can only win if P2 folds.
P1(2) can:
- **Check/Pass:** If P1 checks, the game moves to the next round. Since P1(Ace) always bets, checking reveals P1 has a 2. P2 will never fold to a subsequent bet from a "Check" line, and will win at showdown. Thus, Checking leads to a loss of the Ante (-0.5).
- **Bet (Bluff):** P1 can mimic the Ace to force P2 to fold.

### 3. Player 2 Strategy
P2 knows P1(Ace) always bets.
When facing a bet, P2 must decide whether to Call or Fold.
P2 acts as a "Bluff Catcher".
To prevent P1(2) from bluffing profitably, P2 must call with sufficient frequency.
The pot odds for a pot-sized bet are 2:1 (Call 1 to win Pot 2 + Call 1 = 3).
P2 should call with probability $y = 50\%$ to make P1 indifferent to bluffing.

### 4. Equilibrium Analysis
In equilibrium:
- **P1(Ace):** Always Bets.
- **P2:** Calls 50% of the time.
- **P1(2):** Indifferent between Betting and Checking (Folding).
  - EV(Check) = -0.5 (Ante).
  - EV(Bluff) = -0.5 (by indifference).

Since EV(2) = -0.5, we only need EV(Ace).
Calculated previously:
$EV(A) = 2.875$

Total EV:
$p \cdot EV(A) + (1-p) \cdot EV(2) = 0$
$p(2.875) + (1-p)(-0.5) = 0$
$2.875p - 0.5 + 0.5p = 0$
$3.375p = 0.5$
$p = \frac{0.5}{3.375} = \frac{4}{27}$

### Conclusion
The new rule (Checks proceed to next round) does not change the result because Checking is dominated by (or equivalent to) folding for Player 1 holding a 2, given that Player 1 holding an Ace always bets to maximize value.

The fair value is $p = 4/27 \approx 0.1481$.
