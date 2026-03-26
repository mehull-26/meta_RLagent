# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""
My Game Environment Implementation.

A simple test environment that echoes back messages sent to it.
Perfect for testing HTTP server infrastructure.
"""

from uuid import uuid4

from openenv.core.env_server.interfaces import Environment
from openenv.core.env_server.types import State

try:
    from ..models import MyGameAction, MyGameObservation
except ImportError:
    from models import MyGameAction, MyGameObservation

SIZE = 5
START = (0, 0)
GOAL = (4, 4)


class MyGameEnvironment(Environment):
    """
    A simple echo environment that echoes back messages.

    This environment is designed for testing the HTTP server infrastructure.
    It maintains minimal state and simply echoes back whatever message it receives.

    Example:
        >>> env = MyGameEnvironment()
        >>> obs = env.reset()
        >>> print(obs.echoed_message)  # "My Game environment ready!"
        >>>
        >>> obs = env.step(MyGameAction(message="Hello"))
        >>> print(obs.echoed_message)  # "Hello"
        >>> print(obs.message_length)  # 5
    """

    # Enable concurrent WebSocket sessions.
    # Set to True if your environment isolates state between instances.
    # When True, multiple WebSocket clients can connect simultaneously, each
    # getting their own environment instance (when using factory mode in app.py).
    SUPPORTS_CONCURRENT_SESSIONS: bool = True

    def __init__(self):
        """Initialize the my_game environment."""

        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._player = START
        self._reset_count = 0

    def reset(self) -> MyGameObservation:
        """
        Reset the environment.

        Returns:
            MyGameObservation with a ready message
        """

        # fresh episode — player goes back to start
        self._state = State(episode_id=str(uuid4()), step_count=0)
        self._reset_count += 1
        self._player = START

        return self._make_obs(reward=0.0, done=False)

    # type: ignore[override]

    def step(self, action: MyGameAction) -> MyGameObservation:
        """
        Execute a step in the environment by echoing the message.

        Args:
            action: MyGameAction containing the message to echo

        Returns:
            MyGameObservation with the echoed message and its length
        """
        self._state.step_count += 1
        r, c = self._player

        # try moving
        if action.direction == "up":
            new = (r-1, c)
        elif action.direction == "down":
            new = (r+1, c)
        elif action.direction == "left":
            new = (r, c-1)
        elif action.direction == "right":
            new = (r, c+1)

        # check if new position is inside the grid
        if 0 <= new[0] < SIZE and 0 <= new[1] < SIZE:
            self._player = new       # valid move
            wall_hit = False
        else:
            wall_hit = True          # stay in place

        # manhattan distance to goal
        dist = abs(self._player[0] - GOAL[0]) + abs(self._player[1] - GOAL[1])

        # reached the goal?
        if self._player == GOAL:
            reward = 10.0
            done = True
        elif wall_hit:
            reward = -1.0            # small penalty for hitting a wall
            done = False
        else:
            reward = -dist * 0.1     # closer to goal = less negative
            done = False

        return self._make_obs(reward=reward, done=done)

    @property
    def state(self) -> State:
        """
        Get the current environment state.

        Returns:
            Current State with episode_id and step_count
        """
        return self._state

    # helper — builds the observation from current state
    def _make_obs(self, reward: float, done: bool) -> MyGameObservation:
        # build empty grid
        grid = [['.' for _ in range(SIZE)] for _ in range(SIZE)]

        # place goal first, then player (so player overwrites if same cell)
        grid[GOAL[0]][GOAL[1]] = 'G'
        grid[self._player[0]][self._player[1]] = 'P'

        return MyGameObservation(
            player_pos=self._player,
            goal_pos=GOAL,
            grid=grid,
            done=done,
            reward=reward,
        )
