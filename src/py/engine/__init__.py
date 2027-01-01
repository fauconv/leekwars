# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Package du moteur pour leekwars."""

from .action import Action, MoveAction, SetWeaponAction, UseChipAction, UseWeaponAction
from .board import Board
from .boardcell import BoardCell, InterCellInfo, RelativeCell
from .boardeffect import BoardEffect
from .boardleek import BoardAllie, BoardEnemy, BoardLeek, BoardMe
from .constants import AOE_DEC_DIAG_FACTOR, AOE_DEC_LINE_FACTOR, SET_WEAPON_COST
from .defaultstrategy import DefaultStrategy
from .functions import dictfirst, dictpush
from .round import RealRound, Round, SimulatedRound
from .roundleek import RoundAllie, RoundEnemy, RoundLeek, RoundMe
from .roundtool import RoundChip, RoundTool, RoundWeapon
from .strategy import Strategy
from .tool import ChipTool, Tool, WeaponTool

__all__ = [
    "AOE_DEC_DIAG_FACTOR",
    "AOE_DEC_LINE_FACTOR",
    "SET_WEAPON_COST",
    "Action",
    "Board",
    "BoardAllie",
    "BoardCell",
    "BoardEffect",
    "BoardEnemy",
    "BoardLeek",
    "BoardMe",
    "ChipTool",
    "DefaultStrategy",
    "InterCellInfo",
    "MoveAction",
    "RealRound",
    "RelativeCell",
    "Round",
    "RoundAllie",
    "RoundChip",
    "RoundEnemy",
    "RoundLeek",
    "RoundMe",
    "RoundTool",
    "RoundWeapon",
    "SetWeaponAction",
    "SimulatedRound",
    "Strategy",
    "Tool",
    "UseChipAction",
    "UseWeaponAction",
    "WeaponTool",
    "dictfirst",
    "dictpush"
]
