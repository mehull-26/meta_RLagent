# Copyright (c) Meta Platforms, Inc. and affiliates.
# All rights reserved.
#
# This source code is licensed under the BSD-style license found in the
# LICENSE file in the root directory of this source tree.

"""
Data models for the My Game Environment.

The my_game environment is a simple test environment that echoes back messages.
"""

from openenv.core.env_server.types import Action, Observation
from pydantic import Field
from typing import Literal


class MyGameAction(Action):
    """Action for the My Game environment."""

    direction: Literal["up", "down", "left", "right"]


class MyGameObservation(Observation):
    """Observation from the My Game environment."""

    player_pos: tuple[int, int] = Field(description="(row, col) of the player")
    goal_pos:   tuple[int, int] = Field(description="(row, col) of the goal")
    grid:       list[list[str]] = Field(
        description="5x5 grid. P=player, G=goal, .=empty")
