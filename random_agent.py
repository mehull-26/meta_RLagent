import random
from my_game.client import MyGameEnv
from my_game.models import MyGameAction

ACTIONS = ["up", "down", "left", "right"]


def random_agent():
    return MyGameAction(direction=random.choice(ACTIONS))


with MyGameEnv(base_url="http://localhost:8000").sync() as client:

    for episode in range(3):
        result = client.reset()
        total_reward = 0.0
        steps = 0

        print(f"\n=== Episode {episode+1} ===")

        while not result.observation.done:
            action = random_agent()
            result = client.step(action)
            total_reward += result.reward
            steps += 1

            # stop if agent is just wandering forever
            if steps >= 50:
                print("ran out of steps")
                break

        print(
            f"steps: {steps}  total_reward: {total_reward:.2f}  reached_goal: {result.observation.done}")
