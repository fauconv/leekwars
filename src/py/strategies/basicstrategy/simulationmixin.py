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
from leekwars.src.py.utils import dictfirst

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
        """Effectue la simulation d anticipation."""
        w = dictfirst(Board.boardMe.weaponTools)
        if w is not None:
            l = Board.centerBoardCell.getRelativeCells([w])
            GD.add(l.keys)
            Debug.mark([k for k in l],Color.BLUE)
