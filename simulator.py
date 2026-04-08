def simulate(state, action):
    pollution = state["pollution"]
    economy = state["economy"]
    satisfaction = state["satisfaction"]

    tax = action["tax"]
    subsidy = action["subsidy"]
    regulation = action["regulation"]

    # 🔹 1. Direct Policy Effects
    pollution -= (tax * 4 + regulation * 6)
    economy -= (tax * 3 + regulation * 2)
    economy += subsidy * 5
    satisfaction += subsidy * 4
    satisfaction -= tax * 2

    # 🔹 2. Interdependency Effects (VERY IMPORTANT)
    # High pollution reduces satisfaction
    if pollution > 70:
        satisfaction -= 3

    # Strong economy improves satisfaction
    if economy > 75:
        satisfaction += 2

    # Weak economy reduces satisfaction
    if economy < 40:
        satisfaction -= 4

    # 🔥 3. Side Effects (REAL-WORLD COMPLEXITY)

    # High tax → black market → economy loss
    if tax > 0.7:
        economy -= 4
        satisfaction -= 1

    # High subsidy → corruption risk
    if subsidy > 0.8:
        satisfaction -= 3

    # Over-regulation → industrial slowdown
    if regulation > 0.7:
        economy -= 3

    # 🔥 4. Policy Imbalance Penalty
    # If all values are extreme → instability
    if tax > 0.8 and subsidy > 0.8:
        economy -= 2
        satisfaction -= 2

    # 🔹 5. Natural Recovery / Decay (adds realism)
    pollution *= 0.98   # slight natural reduction
    economy *= 0.99     # small decay
    satisfaction *= 0.995

    # 🔹 6. Clamp values (0–100)
    pollution = max(0, min(100, pollution))
    economy = max(0, min(100, economy))
    satisfaction = max(0, min(100, satisfaction))

    return {
        "pollution": round(pollution, 2),
        "economy": round(economy, 2),
        "satisfaction": round(satisfaction, 2)
    }