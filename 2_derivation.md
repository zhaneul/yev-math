# Modified Poker Game Derivation (Rev. 2)

## 1. Problem Statement

We consider a zero-sum game with two players:
- **Player 1 (P1):** Dealt **Ace** (prob $p$) or **2** (prob $1-p$).
- **Player 2 (P2):** Dealt **King** (prob 1).
- **Stakes:** Both start with $13.50. Ante is $0.50. Starting Stack $13.00, Starting Pot $1.00.
- **Structure:** 3 Betting Rounds.
  - P1 acts first: Bet Pot or Check.
  - If P1 Bets: P2 can Call or Fold.
  - If P1 Checks: Game moves to next round (or Showdown).
  - P2 cannot initiate betting.
- **Showdown:** Ace > King > 2.

**Objective:** Find $p$ such that the Game Value to P1 is 0.

## 2. Strategic Analysis

### 2.1 Player 1 Strategy with Ace
P1 with an Ace holds the "nuts" (unbeatable hand).
- **Goal:** Maximize the pot size.
- **Options:** Bet or Check.
- **Reasoning:** Since P2 cannot bet, checking yields a pot of $1$ (if check-down) or allows P2 to fold for free later. Betting builds the pot.
- **Dominance:** Betting strictly dominates Checking for P1(Ace).
- **Strategy:** **Always Bet** ($B_1, B_2, B_3$).

### 2.2 Player 2 Strategy (Bluff Catching)
P2 faces a sequence of bets from P1. P2 knows P1 bets with Aces (Value) and 2s (Bluff).
P2 must call frequently enough to make P1 indifferent to bluffing with a 2.

**Pot Odds Analysis:**
- Bet Size = Pot Size ($P$).
- If P2 Calls: Risks $P$ to win Pot ($2P$) + Bet ($P$) = $3P$.
- P2 gets 2:1 odds on a call.
- P1 risks $P$ to win $P$. P1 needs folds $> 50\%$ to profit immediately.

**Equilibrium Frequency:**
To make P1 indifferent between Bluffing and Checking (giving up) at any node, P2 must call with conditional probability $y = 0.5$.

**Verification of Indifference:**
If P1 bluffs $P$:
$EV_{bluff} = P(Fold) \cdot Pot - P(Call) \cdot Bet$
$0 = (1-y) \cdot P - y \cdot P$
$P - yP - yP = 0 \implies P = 2yP \implies y = 0.5$.

So P2 calls 50% of the time at R1, R2, and R3 (conditional on facing a bet).

### 2.3 Player 1 Strategy with 2 (Bluff)
P1 with a 2 loses at showdown.
P1 can Check (give up) or Bet (Bluff).
- **Check:** P1 Checks. P1(Ace) would have bet. P2 knows P1 has a 2. P2 never folds. P1 loses Showdown.
  - **Payoff:** Loss of Ante = $-0.5$.
- **Bluff:** P1 Bets. P2 calls 50% of the time.
  - Since P2 is playing the optimal bluff-catching strategy ($y=0.5$), the EV of bluffing is exactly equal to the EV of giving up.
  - **Payoff:** $-0.5$.

**Multi-Round Consistency:**
Even if P1 bluffs R1 and gets called, the EV of the next decision (Bluff R2 vs Check R2) is still equalized by P2's strategy.
Thus, $EV(2) = -0.5$.

## 3. Expected Value Calculation

We require the total Expected Value of the game to be 0.
$V = p \cdot EV(A) + (1-p) \cdot EV(2) = 0$

### 3.1 Calculate EV(Ace)
P1(Ace) always bets. P2 calls 50% (conditional).

**Path Analysis:**
1.  **R1 Bet ($1$):**
    *   **P2 Folds (0.5):** P1 wins Pot ($1$). Net Profit: $+0.5$ (1 - Ante 0.5).
    *   **P2 Calls (0.5):** Pot becomes $3$. Go to R2.
2.  **R2 Bet ($3$):**
    *   **P2 Folds (0.5):** P1 wins Pot ($3$). Invested: $0.5$ (Ante) + $1$ (R1) = $1.5$.
        *   Profit: $3 - 1.5 = +1.5$.
    *   **P2 Calls (0.5):** Pot becomes $9$. Go to R3.
3.  **R3 Bet ($9$):**
    *   **P2 Folds (0.5):** P1 wins Pot ($9$). Invested: $1.5 + 3 = 4.5$.
        *   Profit: $9 - 4.5 = +4.5$.
    *   **P2 Calls (0.5):** Pot becomes $27$. Showdown.
        *   P1 Wins $27$. Invested: $4.5 + 9 = 13.5$.
        *   Profit: $27 - 13.5 = +13.5$.

**Summation:**
$EV(A) = 0.5(0.5) + 0.5 [ 0.5(1.5) + 0.5 [ 0.5(4.5) + 0.5(13.5) ] ]$
$EV(A) = 0.25 + 0.25(1.5) + 0.125(4.5) + 0.125(13.5)$
$EV(A) = 0.25 + 0.375 + 0.5625 + 1.6875$
$EV(A) = 2.875$

### 3.2 Solve for p
$p(2.875) + (1-p)(-0.5) = 0$
$2.875p - 0.5 + 0.5p = 0$
$3.375p = 0.5$
$p = \frac{0.5}{3.375} = \frac{1/2}{27/8} = \frac{4}{27}$

## 4. Verification

Computational results from `solve_poker.py` using Linear Programming:
- **Fair p:** $0.1481481...$ which matches $4/27$.
- **Game Value:** $0.0$ at this $p$.
- **Strategies:**
  - P1(Ace): Pure Strategy [Bet, Bet, Bet].
  - P1(2): Mixed Strategy (Check, Bet-Check, Bet-Bet-Check, etc.).
  - P2: Conditional Call Prob $\approx 50\%$.

## 5. Conclusion
The fair probability is **$p = 4/27$**.

