#############################################################################
# RoundLeek
#############################################################################
from __future__ import annotations
from typing import TYPE_CHECKING
from enum import IntFlag
from abc import ABC
from .roundtool import RoundWeapon, RoundChip, RoundTool
from .action import Action
from ..boardleek import BoardLeek, BoardAllie, BoardEnemy, BoardMe
from ..boardcell import InterCellInfo
if TYPE_CHECKING:
    from .round import Round

class RoundLeek(ABC):
    
    class MoveState(IntFlag):
        UNKNOWN = 0
        NO_MOVE = 1
        APPROACH = 2
        ESCAPE = 4
        CENTER = 8
        DECENTER = 16
    
    class CombatState(IntFlag):
        HEAL = 0
        PROTECT = 1
        BUFF = 2
        DEBUFF = 4
        ATTACKED = 8
        DAMAGED = 16

    id:int
    roundObj:"Round"
    leek:"BoardLeek"
    currentCellId:int #cellid dans le sens de boardCell
    roundWeapon:RoundWeapon
    roundWeapons:list[RoundWeapon]
    roundChips:list[RoundChip]
    roundTools:dict[int,RoundTool]

    actionsStack:list[Action]
    simulatedActions:list[Action]

    moveState:RoundLeek.MoveState # qu a fait l'enemi pendant son tour en terme de deplacement ou comment ai je bouger au tour precedant
    combatState:RoundLeek.CombatState # qu a fait l'enemi pendant son tour en terme de combat ou ai je ete blaisse ou affecte pendant le tour de l ennemi

    minTP:int
    maxTP:int
    midTP:int
    maxTotalLife:int
    minTotalLife:int
    midTotalLife:int
    maxLife:int
    midLife:int
    minLife:int
    minResistance:int
    maxResistance:int
    midResistance:int
    minAgility:int
    maxAgility:int
    midAgility:int
    minStrength:int
    maxStrength:int
    midStrength:int
    minMagic:int
    maxMagic:int
    midMagic:int
    minScience:int
    maxScience:int
    midScience:int
    minWisdom:int
    maxWisdom:int
    midWisdom:int
    minAbsoluteShield:int
    maxAbsoluteShield:int
    midAbsoluteShield:int
    minRelativeShield:int
    maxRelativeShield:int
    midRelativeShield:int
    minDmgReturn:int
    maxDmgReturn:int
    midDmgReturn:int
    minMP:int
    maxMP:int
    midMP:int
    minPower:int
    maxPower:int
    midPower:int

    maxInjury:int
    midInjury:int
    minInjury:int
  
    maxAOERange:int

    """
      public Map<string,Map<integer,Array<Array<integer|boolean>>>> appliedEffectCategories = [:]
      public Map<string,Array<ToolRound>> toolCategories = [:]

    """

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", leek:BoardLeek|RoundLeek):
        """constructeur
            @param roundObj : le round auquel appartient le leekRound
            @param leek :
                - si c est un leek : cree le leekround correspondant
                - si c est un leekround : clone le leekround
        """
        pass

#############################################################################
# RoundAllie
#############################################################################
class RoundAllie(RoundLeek):

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", leek:BoardAllie|RoundAllie):
        super().__init__(roundObj, leek)

#############################################################################
# RoundEnemy
#############################################################################
class RoundEnemy(RoundLeek):

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", leek:BoardEnemy|RoundEnemy, myInter:list[InterCellInfo]|None = None, previousRoundEnemy:RoundEnemy|None = None):
        pass

#############################################################################
# RoundMe
#############################################################################
class RoundMe(RoundLeek):

    relativeCenterCell:Cell|None
    pathToCenter:list[Cell]

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", leek:BoardMe|RoundMe, previousRoundMe:RoundMe|None = None):
        super().__init__(roundObj, leek)
        pass



