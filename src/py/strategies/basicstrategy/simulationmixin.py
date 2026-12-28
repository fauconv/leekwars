# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Algo de la simulation."""

from abc import ABC

from leekwars.src.py.engine import (
    Board,
    BoardEffect,
    BoardEnemy,
    BoardMe,
    RoundEnemy,
    RoundMe,
    RoundWeapon,
)
from leekwars.src.py.gamedebug import GD


########################################################################################
# SimulationMixin
########################################################################################
class SimulationMixin(ABC):
    """Algo de la simulation."""

    boardEnemy:BoardEnemy
    roundMe:RoundMe
    roundEnemy:RoundEnemy

    ##
    # simulation
    ##
    def simulation(self) -> None:
        pass