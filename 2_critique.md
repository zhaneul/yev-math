# Critique of Derivation 2

This document critiques `2_derivation.md` with the goals and standards in `AGENTS.md`: **self-sufficient derivations**, mathematically correct equilibrium reasoning, and **synchronization with the code** (`solve_poker.py`).

---

## Summary

`2_derivation.md` is a material improvement over Step 1: it includes the previously missing explicit computation of \(EV(A)\) and is clearer about the pot path along the “always bet” line.

However, the derivation still relies on several **keystone claims that are not proved as written**, especially around (i) “Ace always bets”/“checking reveals 2”, and (ii) “P2 calls 50% at every round.” In a multi-round game with continuation play, these claims require explicit equilibrium/continuation-value reasoning (or computational extraction of equilibrium strategies) to meet the repo’s self-sufficiency standard.

Additionally, the “Verification” section currently attributes solver outputs that `solve_poker.py` does not print, and the solver contains a payoff bug that undermines any strong “code confirms” statements until fixed.

---

## Issue 1: “Betting strictly dominates checking for Ace” is too strong and not justified

**Location:** `2_derivation.md`, Section 2.1 (“Player 1 Strategy with Ace”)

**Claim:** “Betting strictly dominates Checking for P1(Ace). Strategy: Always Bet.”

**Problem:** “Dominance” is a universal property (“better against any opponent strategy”), not “better in equilibrium.” In extensive-form settings, “slow-playing” the nuts can be optimal against some opponents because it can change later calling behavior. Even in this game (where P2 cannot initiate betting), it is not established that checking can *never* increase \(EV\) for Ace against some P2 strategies.

**Why it matters:** Downstream, Step 2 relies on “Ace always bets” to assert “checking reveals a 2,” which then drives the simplified analysis of \(EV(2)\).

**Recommendation:** Replace “strictly dominates” with one of:
- **Equilibrium statement + proof**: “In equilibrium, Ace bets at each reached information set,” with a justification (e.g., backward induction / deviation argument).
- **Equilibrium statement + computation**: “In the LP equilibrium, P1(Ace) bets with probability 1 at each reachable node,” backed by actually extracting the equilibrium strategy from the solver.
- **Narrower, explicit assumption**: explicitly assume a strategy class (e.g., Ace always bets), then state that the derived \(p\) is conditional on that assumption, and verify via code.

---

## Issue 2: “Checking reveals P1 has a 2” is not proved

**Location:** `2_derivation.md`, Section 2.3 (“Player 1 Strategy with 2”)

**Claim:** “Since P1(Ace) would have bet, checking reveals P1 has a 2.”

**Problem:** This is only valid if it has been shown that P1(Ace) checks with probability \(0\) at the relevant information sets in equilibrium. Step 2 asserts this using the unproven dominance claim from Issue 1.

**Recommendation:** Either:
- prove \(P(\text{check}\mid A)=0\) in equilibrium, or
- treat checking as an action available for Ace with some probability, update P2’s beliefs accordingly, and re-derive the continuation incentives.

---

## Issue 3: “P2 calls 50% at R1, R2, and R3” uses one-street logic in a multi-street continuation game

**Location:** `2_derivation.md`, Section 2.2 (“Player 2 Strategy”)

Step 2 derives \(y=0.5\) from:
\[
EV_{\text{bluff}} = (1-y)\cdot P - y\cdot P
\]
which is the standard “pot-sized bet” indifference calculation when the decision ends the game (or when the continuation value after a call is exactly \(-P\) relative to folding).

**Problem:** In Round 1 and Round 2, a call **does not end the game**. After a call:
- P1 has further decisions (continue bluffing or give up),
- P2 has further decisions at later nodes,
- hence the correct indifference condition must incorporate the **continuation value** after the call.

So the equality \(y=0.5\) at *every* bet node is not established by the local pot-odds calculation alone.

**Recommendation:** Provide a backward-induction / continuation-value argument proving that the continuation values imply the same \(y=0.5\) at each reached node (if that’s the intended equilibrium), or compute the equilibrium node-by-node call frequencies from the solver and state those.

---

## Issue 4: The game has 7 distinct P2 response nodes; Step 2 collapses them into “R1/R2/R3”

**Location:** `2_derivation.md`, Sections 2.2–2.3

In the modeled extensive-form game (`solve_poker.py`), P2 has **7 distinct decision nodes** corresponding to “facing a bet” after different histories. These nodes can carry different beliefs about whether P1 holds Ace vs 2 and can therefore have different equilibrium call frequencies.

**Recommendation:** For a self-sufficient derivation, either:
- analyze the relevant nodes explicitly (at least all nodes reached with positive probability in equilibrium), or
- prove that the nodes are equivalent / off-path and can be ignored without affecting the value computation.

---

## Issue 5: The “Verification” section overclaims what `solve_poker.py` actually outputs

**Location:** `2_derivation.md`, Section 4 (“Verification”)

Step 2 claims the solver reports equilibrium strategies (e.g., “P1(Ace) pure [Bet, Bet, Bet]”, “P2 conditional call prob ≈ 50%”). But `solve_poker.py` as written prints only:
- \(V(0)\) and \(V(1)\),
- the root \(p\) such that \(V(p)=0\).

It does **not** extract the equilibrium mixed strategies for P1/P2 or the node-by-node marginal call/fold rates, so the verification text is not currently supported by the program output.

**Recommendation:** Either:
- modify/add code to extract equilibrium strategies and report those marginal frequencies, or
- rewrite Section 4 to only claim what is directly printed (e.g., “LP root-finding returns \(p\approx 0.148148\)”).

---

## Issue 6: `solve_poker.py` contains a payoff bug that weakens solver-based validation

**Location:** `solve_poker.py`, Round 3 branch “Check, Check, Bet; P2 folds”

There is an early `return pot` in a branch where the comments indicate the correct net profit should be \(0.5\), and a later return computing \(0.5\) is unreachable. This can change the payoff matrix entries and therefore can change the computed fair \(p\).

**Recommendation:** Fix this bug before using the solver as strong evidence. After fixing, re-run and confirm that the fair \(p\) remains \(4/27\).

---

## Issue 7: \(EV(2)=-0.5\) is asserted but not proved under the multi-round equilibrium

**Location:** `2_derivation.md`, Section 2.3 (“Player 1 Strategy with 2”)

Step 2 concludes \(EV(2)=-0.5\) based on indifference induced by P2 calling “50% at each round.” But in a multi-round game, \(EV(2)\) depends on P1’s continuation strategy after being called and on P2’s continuation responses, which are not fully analyzed.

**Recommendation:** Explicitly define the continuation game when P1 holds 2 and is called in earlier rounds, and prove that the equilibrium continuation values make P1 indifferent (or compute \(EV(2)\) from the equilibrium strategies extracted from the LP).

---

## Concrete next-step recommendations (for `3_derivation.md`)

1. **Fix solver correctness first** (so “code confirms” claims are meaningful).
2. **Extract equilibrium strategies/marginals** from the LP:
   - P1(Ace): action probabilities at each P1 node
   - P1(2): action probabilities at each P1 node
   - P2: call probabilities at each of the 7 P2 nodes
3. **Update the derivation accordingly**:
   - replace dominance claims with correct equilibrium arguments (or explicit assumptions),
   - justify (or correct) the “50% calling” claim with continuation values,
   - keep verification claims tightly aligned with actual printed code output.

---

## Bottom line

`2_derivation.md` is directionally strong and the computed \(p=4/27\) is plausible, but Step 2 is **not yet self-sufficiently proved** to repo standards due to missing equilibrium/continuation-value justification and overstated computational verification.


