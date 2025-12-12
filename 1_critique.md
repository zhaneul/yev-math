# Critique of Derivation 1

This document critiques `1_derivation.md`, identifying logical gaps, missing calculations, and areas requiring clarification or verification.

---

## Issue 1: Missing EV(Ace) Calculation

**Location:** Section 4, "Equilibrium Analysis"

**Problem:** The derivation states:

> Calculated previously: $EV(A) = 2.875$

This value appears without any supporting calculation. According to the project standards (AGENTS.md), derivation files must be **self-sufficient** and include all step-by-step logic.

**Verification:** Assuming P2 calls 50% at each round, the calculation is:

| Outcome | Probability | P1 Investment | Pot Won | Profit |
|---------|-------------|---------------|---------|--------|
| R1 Fold | 0.50 | 1.50 | 1.00 | 0.50 |
| R2 Fold | 0.25 | 4.50 | 3.00 | 1.50 |
| R3 Fold | 0.125 | 13.50 | 9.00 | 4.50 |
| Showdown Win | 0.125 | 13.50 | 27.00 | 13.50 |

Wait—these profit values need re-examination. Let me recalculate:

- **R1 Fold (P2 folds at R1):** P1 bets 1 into pot 1. P2 folds. P1 wins pot of 1. P1 invested 0.5 (ante) + 1 (bet) = 1.5. But P1 takes back their bet (1) plus original pot (1). Profit = 1 - 0.5 = **0.5**.
- **R2 Fold:** P1 bet R1 (1), P2 called (pot=3). P1 bet R2 (3), P2 folds. P1 invested 0.5 + 1 + 3 = 4.5. P1 wins pot of 3. Profit = 3 - (0.5 + 1) = **1.5**.
- **R3 Fold:** P1 bet R1→R2 called, P1 bet R3 (9), P2 folds. P1 invested 0.5 + 1 + 3 + 9 = 13.5. P1 wins pot of 9. Profit = 9 - (0.5 + 1 + 3) = **4.5**.
- **Showdown:** P2 calls all bets. Final pot = 27. P1 invested 13.5. Profit = 27 - 13.5 = **13.5**.

\[
EV(A) = 0.5(0.5) + 0.25(1.5) + 0.125(4.5) + 0.125(13.5)
\]
\[
= 0.25 + 0.375 + 0.5625 + 1.6875 = 2.875 \checkmark
\]

The value is correct, but **this calculation must appear in the derivation**.

**Recommendation:** Include the full EV(Ace) calculation with a table or step-by-step breakdown showing each outcome, its probability, and profit.

---

## Issue 2: Oversimplified Equilibrium Analysis

**Location:** Section 3, "Player 2 Strategy"

**Problem:** The derivation claims:

> P2 should call with probability $y = 50\%$ to make P1 indifferent to bluffing.

This assumes a **uniform calling frequency** across all decision points. However, P2 has **7 distinct decision nodes** as identified in the codebase (`solve_poker.py`, lines 20-28):

1. R1 Response (after P1 bets R1)
2. R2 Response (Check R1 → Bet R2)
3. R2 Response (Bet R1 → Call → Bet R2)
4. R3 Response (Check R1 → Check R2 → Bet R3)
5. R3 Response (Check R1 → Bet R2 → Call → Bet R3)
6. R3 Response (Bet R1 → Call → Check R2 → Bet R3)
7. R3 Response (Bet R1 → Call → Bet R2 → Call → Bet R3)

**Question:** Is 50% calling optimal at *every* node, or might the equilibrium involve different frequencies depending on the game history?

For example:
- At node 7 (final bet after full aggression), P2 might call more or less frequently based on the updated probability that P1 holds an Ace given the betting pattern.
- The sequential nature of the game could create information asymmetries that affect optimal calling.

**Recommendation:** Either prove that 50% calling is optimal uniformly, or acknowledge this as a simplification and verify with the LP solver output.

---

## Issue 3: Multi-Round Bluffing Dynamics Are Ignored

**Location:** Section 2, "Player 1 Strategy with 2 (Bluff)"

**Problem:** The derivation treats P1(2)'s bluff decision as a single choice:

> P1(2) can: **Check/Pass** [...] or **Bet (Bluff)**

In reality, if P1(2) bluffs at R1 and P2 calls, P1(2) faces **another decision** at R2:
- Continue bluffing (bet again)?
- Give up (check)?

The equilibrium likely involves P1(2) bluffing at varying frequencies across rounds. This multi-round structure is absent from the analysis.

**Specific Questions:**
1. If P1(2) bluffs at R1 and P2 calls, what should P1(2) do at R2?
2. Does continuing to bluff have positive EV given P2's equilibrium response?
3. How does the "sunk cost" of the R1 bet affect the R2 decision?

**Recommendation:** Extend the analysis to consider the continuation game when P1(2) is called. Either show that P1(2) should check at R2+ (making the R1 bluff the only decision), or model the full multi-round bluff strategy.

---

## Issue 4: Ambiguous Pot Odds Explanation

**Location:** Section 3, "Player 2 Strategy"

**Problem:** The derivation states:

> The pot odds for a pot-sized bet are 2:1 (Call 1 to win Pot 2 + Call 1 = 3).

This is confusing notation:
- "2:1 pot odds" typically means risking 1 to win 2 (your call is 1, pot before call is 2).
- But the parenthetical suggests call 1 to win 3 total, which is "getting 2:1" or pot odds of 1:2.

**Clarification:** For a pot-sized bet into pot $P$:
- Pot after P1's bet: $P + P = 2P$
- P2 must call $P$ to win $2P + P = 3P$ total
- P2 is "getting 2:1 on a call" (risk 1 to win 2 additional)

The conclusion that P2 should call 50% to make P1 indifferent is **correct**. The indifference calculation:

\[
EV(\text{Bluff}) = P(\text{fold}) \cdot (\text{pot}) - P(\text{call}) \cdot (\text{bet}) = 0
\]
\[
(1-y) \cdot P - y \cdot P = 0 \implies y = 0.5
\]

**Recommendation:** Clarify the pot odds language and show the indifference calculation explicitly.

---

## Issue 5: Unverified Claim of Strategy Dominance

**Location:** Section 1, "Player 1 Strategy with Ace"

**Problem:** The derivation claims:

> P1(Ace) has a dominant strategy to **Bet** at every opportunity.
> (Note: P1(Ace) might check to trap if P2 would bet, but P2 is not allowed to initiate betting. So checking just loses value).

This is stated without formal proof. While intuitive, the claim should be verified:

**Argument Sketch:**
- P1(Ace) wins at showdown regardless of pot size.
- Betting increases the pot when P2 calls.
- Checking keeps the pot smaller.
- Since P2 cannot bet, checking has no trapping value.
- Therefore, Bet strictly dominates Check at every node for P1(Ace).

**Verification Needed:** Confirm via the payoff matrix that for P1(Ace), betting always yields ≥ expected value compared to checking, for any P2 strategy.

**Recommendation:** Include a brief dominance argument, or reference the code verification showing Bet > Check for all P2 responses.

---

## Issue 6: No Verification Against the Code

**Location:** Conclusion

**Problem:** The derivation concludes $p = 4/27 \approx 0.1481$, but does not reference the computational verification.

The codebase (`solve_poker.py`) implements a brute-force LP solver that:
1. Enumerates all $128 \times 128$ pure strategy pairs
2. Constructs the full payoff matrix
3. Solves for the game value via linear programming
4. Finds $p$ where $V(p) = 0$

**Verification Needed:**
1. Run `solve_poker.py` and confirm it outputs $p \approx 0.1481$
2. Examine the equilibrium strategies—do they match the simplified analysis?
3. Check if P2's equilibrium involves uniform 50% calling

**Recommendation:** Include the code output as verification. If the code disagrees with $p = 4/27$, the derivation has an error. If it agrees, this strengthens confidence in the result.

---

## Summary of Recommendations

1. **Add EV(Ace) calculation** with explicit probability tree and profit computation.
2. **Justify uniform 50% calling** or acknowledge it as an approximation pending verification.
3. **Address multi-round bluffing** dynamics for P1(2).
4. **Clarify pot odds language** and show the indifference equation.
5. **Prove or verify dominance** of betting for P1(Ace).
6. **Run the solver** and include output as empirical verification.

---

## Suggested Verification Commands

```bash
cd /Users/alezha/Projects/yev-math
uv run solve_poker.py
```

Expected output should confirm $p = 4/27 \approx 0.1481$ or reveal discrepancies.

