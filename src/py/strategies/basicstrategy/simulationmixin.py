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

from .root import Root


########################################################################################
# SimulationMixin
########################################################################################
class SimulationMixin(Root, ABC):
    """Algo de la simulation."""

    ##
    # simulation
    ##
    def simulation(self) -> None:
        pass