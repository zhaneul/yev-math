import numpy as np
from scipy.optimize import linprog, root_scalar

# Game Parameters
INITIAL_STACK = 13.5
ANTE = 0.5
START_POT = 1.0

# Decision Nodes Indices
# P1 Nodes
N_P1_NODES = 7
# 0: R1 Start
# 1: R2 (Check R1)
# 2: R2 (Bet R1 -> Call)
# 3: R3 (Check R1 -> Check R2)
# 4: R3 (Check R1 -> Bet R2 -> Call)
# 5: R3 (Bet R1 -> Call -> Check R2)
# 6: R3 (Bet R1 -> Call -> Bet R2 -> Call)

# P2 Nodes (Response to Bets)
N_P2_NODES = 7
# 0: R1 Response
# 1: R2 Response (Check R1 -> Bet R2)
# 2: R2 Response (Bet R1 -> Call -> Bet R2)
# 3: R3 Response (Check R1 -> Check R2 -> Bet R3)
# 4: R3 Response (Check R1 -> Bet R2 -> Call -> Bet R3)
# 5: R3 Response (Bet R1 -> Call -> Check R2 -> Bet R3)
# 6: R3 Response (Bet R1 -> Call -> Bet R2 -> Call -> Bet R3)

# Investment Tracking
# To calculate profit, we need the total investment by P1.
# Ante: 0.5
# Bets: Variable.

def get_action(strategy_int, node_idx):
    # Returns 1 for Bet/Call, 0 for Check/Fold
    return (strategy_int >> node_idx) & 1

def simulate_hand(card, p1_strat, p2_strat):
    """
    Simulates one hand.
    Returns P1's profit.
    """
    # State tracking
    pot = 1.0
    p1_invested = 0.5
    
    # --- Round 1 ---
    # P1 Node 0
    p1_act = get_action(p1_strat, 0)
    
    if p1_act == 0: # Check
        # Go to Round 2 (Pot 1)
        # --- Round 2 (from Check) ---
        # P1 Node 1
        p1_act_r2 = get_action(p1_strat, 1)
        
        if p1_act_r2 == 0: # Check
            # Go to Round 3 (Pot 1)
            # --- Round 3 (from Check, Check) ---
            # P1 Node 3
            p1_act_r3 = get_action(p1_strat, 3)
            
            if p1_act_r3 == 0: # Check
                return showdown(card, pot, p1_invested)
            else: # Bet 1
                p1_invested += 1.0
                # P2 Node 3
                p2_act = get_action(p2_strat, 3)
                if p2_act == 0: # Fold
                    return pot # P1 wins pot (1) + p1_bet(1)? No, Pot was 1. P1 bets 1. Pot is 2. P2 folds. P1 takes 2. Net: 2 - Invested(1.5) = 0.5.
                    # Simplified: if P2 folds, P1 wins the Pot Before Bet + P2's Call(0).
                    # Actually: P1 takes existing pot (1) + his own bet (1).
                    # Profit = (1+1) - (0.5+1) = 0.5.
                    # General Rule: If P2 folds, Profit = Pot_Before_Bet - P1_Inv_Before_Bet.
                    # Here: 1.0 - 0.5 = 0.5.
                    return 1.0 - 0.5
                else: # Call 1
                    pot = 3.0 # 1 + 1 + 1
                    return showdown(card, pot, p1_invested)

        else: # Bet 1
            p1_invested += 1.0
            # P2 Node 1
            p2_act = get_action(p2_strat, 1)
            if p2_act == 0: # Fold
                return 1.0 - 0.5
            else: # Call 1
                pot = 3.0
                # Go to Round 3 (from Check, Bet, Call)
                # --- Round 3 ---
                # P1 Node 4
                p1_act_r3 = get_action(p1_strat, 4)
                if p1_act_r3 == 0: # Check
                    return showdown(card, pot, p1_invested)
                else: # Bet 3
                    p1_invested += 3.0
                    # P2 Node 4
                    p2_act_r3 = get_action(p2_strat, 4)
                    if p2_act_r3 == 0: # Fold
                        return 3.0 - (p1_invested - 3.0) # Pot before bet - Inv before bet
                    else: # Call 3
                        pot = 9.0
                        return showdown(card, pot, p1_invested)

    else: # Bet 1
        p1_invested += 1.0
        # P2 Node 0
        p2_act = get_action(p2_strat, 0)
        
        if p2_act == 0: # Fold
            return 1.0 - 0.5
        else: # Call 1
            pot = 3.0
            # Go to Round 2 (from Bet, Call)
            # --- Round 2 ---
            # P1 Node 2
            p1_act_r2 = get_action(p1_strat, 2)
            
            if p1_act_r2 == 0: # Check
                # Go to Round 3 (from Bet, Call, Check)
                # --- Round 3 ---
                # P1 Node 5
                p1_act_r3 = get_action(p1_strat, 5)
                if p1_act_r3 == 0: # Check
                    return showdown(card, pot, p1_invested)
                else: # Bet 3
                    p1_invested += 3.0
                    # P2 Node 5
                    p2_act_r3 = get_action(p2_strat, 5)
                    if p2_act_r3 == 0: # Fold
                        return 3.0 - (p1_invested - 3.0)
                    else: # Call 3
                        pot = 9.0
                        return showdown(card, pot, p1_invested)
            
            else: # Bet 3
                p1_invested += 3.0
                # P2 Node 2
                p2_act_r2 = get_action(p2_strat, 2)
                
                if p2_act_r2 == 0: # Fold
                    return 3.0 - (p1_invested - 3.0)
                else: # Call 3
                    pot = 9.0
                    # Go to Round 3 (from Bet, Call, Bet, Call)
                    # --- Round 3 ---
                    # P1 Node 6
                    p1_act_r3 = get_action(p1_strat, 6)
                    
                    if p1_act_r3 == 0: # Check
                        return showdown(card, pot, p1_invested)
                    else: # Bet 9
                        p1_invested += 9.0
                        # P2 Node 6
                        p2_act_r3 = get_action(p2_strat, 6)
                        
                        if p2_act_r3 == 0: # Fold
                            return 9.0 - (p1_invested - 9.0)
                        else: # Call 9
                            pot = 27.0
                            return showdown(card, pot, p1_invested)

def showdown(card, pot, invested):
    # P1 Ace wins
    # P1 2 loses
    if card == 'A':
        return pot - invested
    else:
        return -invested

def compute_matrices():
    # Evaluate all 128 x 128 pure strategy pairs
    n_strats = 128
    U_A = np.zeros((n_strats, n_strats))
    U_2 = np.zeros((n_strats, n_strats))
    
    for i in range(n_strats):
        for j in range(n_strats):
            U_A[i, j] = simulate_hand('A', i, j)
            U_2[i, j] = simulate_hand('2', i, j)
            
    return U_A, U_2

def solve_game(p, U_A, U_2):
    # Construct payoff matrix for the extensive form game
    # P1 Strategy is pair (s_A, s_2). Indices i, k.
    # P2 Strategy is s_P2. Index j.
    # M[(i,k), j] = p * U_A[i, j] + (1-p) * U_2[k, j]
    
    # We want to solve: max v s.t. M^T x >= v
    # But M is huge (16384 x 128).
    # Primal form (for P1 max):
    # Variables: x (16384 probabilities), v.
    # Constraints: 128 (one for each P2 strat).
    # This is efficient for Dual Simplex or Interior Point.
    
    # Construct M
    # Use broadcasting
    # U_A: (128, 128) -> (128, 1, 128)
    # U_2: (128, 128) -> (1, 128, 128)
    # M_tensor: (128, 128, 128)
    
    M_tensor = p * U_A[:, np.newaxis, :] + (1 - p) * U_2[np.newaxis, :, :]
    M = M_tensor.reshape(-1, 128) # (16384, 128)
    
    # LP Setup
    # Maximize v
    # s.t. sum(x * M_col_j) >= v  for all j
    # sum(x) = 1
    # x >= 0
    
    # Scipy linprog minimizes c^T x
    # We want to maximize v -> minimize -v
    # Vars: [v, x_0, ... x_N]
    num_vars = 1 + M.shape[0]
    
    c = np.zeros(num_vars)
    c[0] = -1.0 # Minimize -v
    
    # Inequality constraints: v - sum(x_i M_ij) <= 0
    # v + sum(x_i * (-M_ij)) <= 0
    # A_ub shape (128, num_vars)
    
    A_ub = np.zeros((128, num_vars))
    A_ub[:, 0] = 1.0
    A_ub[:, 1:] = -M.T # M.T is (128, 16384)
    
    b_ub = np.zeros(128)
    
    # Equality: sum(x) = 1
    A_eq = np.zeros((1, num_vars))
    A_eq[0, 1:] = 1.0
    b_eq = np.array([1.0])
    
    bounds = [(None, None)] + [(0, None)] * M.shape[0]
    
    # Solve
    res = linprog(c, A_ub=A_ub, b_ub=b_ub, A_eq=A_eq, b_eq=b_eq, bounds=bounds, method='highs')
    
    if res.success:
        return -res.fun # v
    else:
        raise ValueError("LP Failed")

def find_fair_p():
    print("Computing Payoff Matrices...")
    U_A, U_2 = compute_matrices()
    print("Matrices computed.")
    
    def target(p):
        val = solve_game(p, U_A, U_2)
        # print(f"p={p:.4f}, val={val:.4f}")
        return val
        
    # Check bounds
    v0 = target(0.0)
    v1 = target(1.0)
    print(f"V(0) = {v0}")
    print(f"V(1) = {v1}")
    
    if v0 > 0 or v1 < 0:
        print("Root might not exist in [0,1]")
        
    try:
        sol = root_scalar(target, bracket=[0, 1], method='brentq', xtol=1e-5)
        return sol.root
    except Exception as e:
        print(f"Root finding failed: {e}")
        return None

if __name__ == "__main__":
    fair_p = find_fair_p()
    if fair_p is not None:
        print(f"Fair p: {fair_p}")
