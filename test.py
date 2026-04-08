from env.environment import PoliSimEnv
from env.models import Action

env = PoliSimEnv()
obs = env.reset()

for i in range(6):
    action = Action(tax=0.5, subsidy=0.5, regulation=0.5)
    obs, reward, done, _ = env.step(action)
    print(obs, reward)