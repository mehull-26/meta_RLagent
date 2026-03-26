from my_game.client import MyGameEnv
from my_game.models import MyGameAction


def print_grid(grid):
    for row in grid:
        print("  " + " ".join(row))


# .sync() gives you a synchronous wrapper — no async needed
with MyGameEnv(base_url="http://localhost:8000").sync() as client:

    result = client.reset()
    print("=== reset ===")
    print("player:", result.observation.player_pos)
    print_grid(result.observation.grid)

    for direction in ["right", "right", "down", "down", "right", "right", "down", "down"]:
        result = client.step(MyGameAction(direction=direction))
        obs = result.observation
        print(f"\n=== step({direction}) ===")
        print(
            f"player: {obs.player_pos}  reward: {obs.reward}  done: {obs.done}")
        print_grid(obs.grid)
        if obs.done:
            print("reached the goal!")
            break
