from env.models import Observation, Action
from env.simulator import simulate

class PoliSimEnv:

    def __init__(self):
        self.reset()

    def reset(self):
        self.state_data = {
            "pollution": 80,
            "economy": 70,
            "satisfaction": 50,
            "month": 0
        }
        return Observation(**self.state_data)

    def step(self, action: Action):
        # 🔹 Increase time step
        self.state_data["month"] += 1

        # 🔥 STEP 1: Apply Event System (before simulation)
        self.apply_events()

        # 🔹 STEP 2: Apply policy (simulation)
        new_state = simulate(self.state_data, action.dict())
        self.state_data.update(new_state)

        # 🔹 STEP 3: Compute reward
        reward = self.compute_reward()

        # 🔹 STEP 4: Check done
        done = self.state_data["month"] >= 6

        return Observation(**self.state_data), reward, done, {}

    # 🔥 EVENT SYSTEM (VERY IMPORTANT)
    def apply_events(self):
        month = self.state_data["month"]

        # 🌪️ Event 1: Environmental crisis
        if month == 3:
            self.state_data["pollution"] += 10
            self.state_data["economy"] -= 5

        # 📉 Event 2: Economic slowdown
        if month == 5:
            self.state_data["economy"] -= 10
            self.state_data["satisfaction"] -= 5

    # 🔹 Reward function (multi-objective)
    def compute_reward(self):
        p = self.state_data["pollution"]
        e = self.state_data["economy"]
        s = self.state_data["satisfaction"]

        reward = ((100 - p) * 0.4 + e * 0.3 + s * 0.3) / 100
        return round(reward, 2)

    def state(self):
        return self.state_data