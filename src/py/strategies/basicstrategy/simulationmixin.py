# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Algo de la simulation."""

from abc import ABC

from leekwars.src.py.engine import Board, RoundMe, SimulatedRound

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
        w = self.roundMe.roundWeapon
        if w is not None:
            l = Board.centerBoardCell.getRelativeCells([w.tool])
            Debug.mark(list(l),Color.BLUE)

        if Chip.leatherBoots in self.roundMe.roundChips:
            simWithBoot:SimulatedRound = SimulatedRound(Board, Board.currentRound)
            meInSim:RoundMe = simWithBoot.roundMe
            meInSim.roundChips[Chip.leatherBoots].addUseAction(meInSim.currentCell)
            meInSim.executeSimulatedActions()

        
