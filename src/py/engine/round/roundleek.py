#############################################################################
# RoundLeek
#############################################################################
from __future__ import annotations
from typing import TYPE_CHECKING, overload
from enum import IntFlag
from abc import ABC
from .roundtool import RoundWeapon, RoundChip, RoundTool
from .action import Action
from ..boardleek import BoardLeek, BoardAllie, BoardEnemy, BoardMe
from ..boardcell import InterCellInfo
from ..boardeffect import BoardEffect
if TYPE_CHECKING:
    from .round import Round

class RoundLeek(ABC):
    
    class MoveState(IntFlag):
        UNKNOWN  = 0  #
        NO_MOVE  = 1  # le poireau n a pas bouger entre les 2 tour
        APPROACH = 2  # le poireau s est approche de nous
        ESCAPE   = 4  # le poireau s est eloigne de nous
        CENTER   = 8  # le poireau s est approche du centre
        DECENTER = 16 # le poireau s est eloigne du centre
    
    class CombatState(IntFlag):
        UNKNOWN  = 0  #
        PROTECT  = 1  # le poireau se protege
        BUFF     = 2  # le poireau a un buff
        DEBUFF   = 4  # le poireau a un debuff
        ATTACKED = 8  # le poireau a ete attaque par un autre poireau
        DAMAGED  = 16 # le poireau a des domage sur la duree (poison)
        HEAL     = 32 # le poireau s est soigne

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

    moveState:int # qu a fait l'enemi pendant son tour en terme de deplacement ou comment ai je bouger au tour precedant
    combatState:int # qu a fait l'enemi pendant son tour en terme de combat ou ai je ete blaisse ou affecte pendant le tour de l ennemi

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

    appliedEffectCategories:dict[BoardEffect.Category,dict[int,list[list[int|bool]]]]
    """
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
        self.combatState = 0
        self.moveState = 0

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
    @overload
    def __init__(self, roundObj:"Round", leek:RoundEnemy) -> None: ...
    @overload
    def __init__(self, roundObj:"Round", leek:BoardEnemy, myInter:list[InterCellInfo], centerInter:list[InterCellInfo], previousRoundEnemy:RoundEnemy, ) -> None: ...

    def __init__(self, roundObj:"Round", leek:BoardEnemy|RoundEnemy, myInter:list[InterCellInfo]|None = None, centerInter:list[InterCellInfo]|None = None, previousRoundEnemy:RoundEnemy|None = None):
        super().__init__(roundObj, leek)
        if isinstance(leek, RoundEnemy):
            # clonage fait par la classe RoundLeek donc rien a faire
            pass
        elif previousRoundEnemy is not None and myInter is not None and centerInter is not None:

            # on met a jour le comportement de l enemy a partir de son etat precedent
            if previousRoundEnemy.currentCellId == self.currentCellId:
                self.moveState = RoundLeek.MoveState.NO_MOVE
            else:
                d1:int = myInter[self.currentCellId].distance
                d2:int = myInter[previousRoundEnemy.currentCellId].distance
                if d1 < d2:
                    self.moveState = RoundLeek.MoveState.ESCAPE
                else:
                    self.moveState = RoundLeek.MoveState.APPROACH
                d1 = centerInter[self.currentCellId].distance
                d2 = centerInter[previousRoundEnemy.currentCellId].distance
                if d1 > d2:
                    self.moveState += RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState += RoundLeek.MoveState.CENTER
            
            if previousRoundEnemy.midLife < self.midLife: self.combatState += RoundLeek.CombatState.HEAL
            elif previousRoundEnemy.midLife > self.midLife: self.combatState += RoundLeek.CombatState.ATTACKED
            if self.appliedEffectCategories[BoardEffect.Category.PROTECTION]: self.combatState += RoundLeek.CombatState.PROTECT
            if self.appliedEffectCategories[BoardEffect.Category.BUFF]: self.combatState += RoundLeek.CombatState.BUFF
            if self.appliedEffectCategories[BoardEffect.Category.DAMAGE]: self.combatState += RoundLeek.CombatState.DAMAGED
            if self.appliedEffectCategories[BoardEffect.Category.DEBUFF]: self.combatState += RoundLeek.CombatState.DEBUFF #TODO: gerer les debuff qui ne sont pas gerer par la category DEBUFF normale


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



