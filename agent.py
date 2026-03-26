import random
import numpy as np
from my_game.client import MyGameEnv
from my_game.models import MyGameAction

# ── hyperparameters ──────────────────────────────────────────────
EPISODES = 500
MAX_STEPS = 50
LEARNING_RATE = 0.1   # how fast to update Q values
GAMMA = 0.99  # how much to value future rewards
EPSILON_START = 1.0   # start fully random
EPSILON_END = 0.01  # never go fully greedy
EPSILON_DECAY = 0.995  # multiply epsilon by this each episode

ACTIONS = ["up", "down", "left", "right"]

# ── Q-table ──────────────────────────────────────────────────────
# shape: (5 rows, 5 cols, 4 actions)
# q_table[r][c][action_index] = expected future reward
q_table = np.zeros((5, 5, 4))

# ── helpers ──────────────────────────────────────────────────────


def pos_to_state(pos):
    # converts (row, col) tuple into q_table indices
    return pos[0], pos[1]


def choose_action(pos, epsilon):
    if random.random() < epsilon:
        # explore — random action
        return random.randint(0, 3)
    else:
        # exploit — pick action with highest Q value at this position
        r, c = pos_to_state(pos)
        return np.argmax(q_table[r][c])


def update_q(pos, action_idx, reward, next_pos, done):
    r,  c = pos_to_state(pos)
    nr, nc = pos_to_state(next_pos)

    current_q = q_table[r][c][action_idx]

    if done:
        target = reward   # no future, just the reward we got
    else:
        best_future_q = np.max(q_table[nr][nc])
        target = reward + GAMMA * best_future_q

    # move current_q slightly toward target
    q_table[r][c][action_idx] += LEARNING_RATE * (target - current_q)


# ── training loop ─────────────────────────────────────────────────
epsilon = EPSILON_START

with MyGameEnv(base_url="http://localhost:8000").sync() as client:

    for episode in range(EPISODES):

        result = client.reset()
        pos = result.observation.player_pos
        total_reward = 0.0

        for step in range(MAX_STEPS):

            # 1. choose action
            action_idx = choose_action(pos, epsilon)
            action = MyGameAction(direction=ACTIONS[action_idx])

            # 2. take step
            result = client.step(action)
            next_pos = result.observation.player_pos
            reward = result.reward
            done = result.observation.done
            total_reward += reward

            # 3. update Q-table
            update_q(pos, action_idx, reward, next_pos, done)

            pos = next_pos

            if done:
                break

        # decay epsilon after each episode
        epsilon = max(EPSILON_END, epsilon * EPSILON_DECAY)

        # print progress every 50 episodes
        if (episode + 1) % 50 == 0:
            print(
                f"episode {episode+1:4d} | steps: {step+1:3d} | reward: {total_reward:6.2f} | epsilon: {epsilon:.3f}")

print("\n=== learned Q-table ===")
print("best action at each position:")
for r in range(5):
    row = ""
    for c in range(5):
        best = np.argmax(q_table[r][c])
        row += ACTIONS[best][0].upper() + " "  # U D L R
    print(" ", row)
