# Random agent
We tried implementing [random_agent.py](random_agent.py). It doesn't learn yet. It just take random step accumulating reward, but now we will be working with Q learning algorithm now.

# Q learning
Q-learning introduces one thing: **a table that remembers how good each action is from each position.**

## The core idea before any code

Q-learning maintains a table called the **Q-table**. For our 5×5 grid with 4 actions it looks like this:

```
State        up     down   left   right
(0,0)        0.0    0.0    0.0    0.0
(0,1)        0.0    0.0    0.0    0.0
(0,2)        0.0    0.0    0.0    0.0
...
(4,4)        0.0    0.0    0.0    0.0
```

25 states × 4 actions = 100 numbers. That's the entire "model". Those 100 numbers are what get updated as the agent learns.

At the start everything is 0. The agent explores, gets rewards, and after each step it updates one cell in this table using this logic:

```
"the value of (state, action) should be:
 the reward I just got +
 the best possible future reward from where I landed"
```

Over many episodes the table fills up with useful values and the agent starts taking better paths.

---

## The exploration problem

Imagine the Q-table is all zeros at the start. The agent looks at the table and says "all actions look equally good, I'll pick... right". It moves right, gets a reward, updates that cell. Now "right" has a slightly higher value than the others.

Next step — it looks at the table again. "right" is highest. It picks right again. And again. And again.

**The agent gets stuck always picking the same action it tried first**, never discovering that "down" might actually be better. It never explores.

---

## Epsilon-greedy fixes this

Epsilon (ε) is just a probability. Say ε = 0.1.

Every step the agent flips a weighted coin:

```
90% of the time → pick the action with highest Q value  (exploit)
10% of the time → pick a completely random action       (explore)
```

That 10% forces the agent to try new things even when it thinks it knows better.

---

## The trick: decay

You start with ε = 1.0 (fully random, pure exploration) and slowly decrease it each episode toward something like 0.01.

```
Early episodes:  ε = 1.0  → almost always random, exploring everything
Middle episodes: ε = 0.5  → mix of exploring and exploiting
Late episodes:   ε = 0.01 → almost always picks best known action
```

The agent explores when it knows nothing, and exploits once it has learned enough.

---

That's it. Q-table + epsilon-greedy is the entire Q-learning algorithm.
