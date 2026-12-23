#############################################################################
# RoundLeek
#############################################################################
from __future__ import annotations
from typing import TYPE_CHECKING, overload
from enum import IntFlag
from copy import deepcopy
from abc import ABC
from .roundtool import RoundWeapon, RoundChip, RoundTool
from .action import Action
from ..boardleek import BoardLeek, BoardAllie, BoardEnemy, BoardMe
from ..boardcell import InterCellInfo
from ..boardeffect import BoardEffect
from ..tool import Tool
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

    appliedEffectByCategories:dict[BoardEffect.Category,dict[int,list[list[int|bool]]]]
    toolsByCategory:dict[BoardEffect.Category,list[RoundTool]]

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
        self.id = leek.id
        self.roundObj = roundObj
        self.toolsByCategory = {}
        for category in BoardEffect.Category:
            self.toolsByCategory[category] = []

        if isinstance(leek, RoundLeek):
            # clonage
            # peut etre tout remplacer par un deepcopy ?
            self.leek = leek.leek
            self.minTP = leek.minTP
            self.maxTP = leek.maxTP
            self.midTP = leek.midTP;
            self.maxTotalLife = leek.maxTotalLife
            self.minTotalLife = leek.minTotalLife
            self.midTotalLife = leek.midTotalLife
            self.maxLife = leek.maxLife
            self.midLife = leek.midLife
            self.minLife = leek.minLife
            self.minResistance = leek.minResistance
            self.maxResistance = leek.maxResistance
            self.midResistance = leek.midResistance
            self.minAgility = leek.minAgility
            self.maxAgility = leek.maxAgility
            self.midAgility = leek.midAgility
            self.minStrength = leek.minStrength
            self.maxStrength = leek.maxStrength
            self.midStrength = leek.midStrength
            self.minMagic = leek.minMagic
            self.maxMagic = leek.maxMagic
            self.midMagic = leek.midMagic
            self.minScience = leek.minScience
            self.maxScience = leek.maxScience
            self.midScience = leek.midScience
            self.minWisdom = leek.minWisdom
            self.maxWisdom = leek.maxWisdom
            self.midWisdom = leek.midWisdom
            self.minAbsoluteShield = leek.minAbsoluteShield
            self.maxAbsoluteShield = leek.maxAbsoluteShield
            self.midAbsoluteShield = leek.midAbsoluteShield
            self.minRelativeShield = leek.minRelativeShield
            self.maxRelativeShield = leek.maxRelativeShield
            self.midRelativeShield = leek.midRelativeShield
            self.minDmgReturn = leek.minDmgReturn
            self.maxDmgReturn = leek.maxDmgReturn
            self.midDmgReturn = leek.midDmgReturn
            self.minMP = leek.minMP
            self.maxMP = leek.maxMP
            self.midMP = leek.midMP
            self.minPower = leek.minPower
            self.maxPower = leek.maxPower
            self.midPower = leek.midPower
            self.maxInjury = leek.maxInjury
            self.midInjury = leek.midInjury
            self.minInjury = leek.minInjury
            self.maxAOERange = leek.maxAOERange

            self.currentCellId = leek.currentCellId
            self.roundWeapon = leek.roundWeapon
            self.moveState = leek.moveState
            self.combatState = leek.combatState
            self.appliedEffectByCategories = deepcopy(leek.appliedEffectByCategories)

            self.roundTools = {}
            for roundTool in leek.roundChips:
                c = RoundChip(self, roundTool)
                self.__categoriseTool(c)
                self.roundChips.append(c)
            for roundTool in leek.roundWeapons:
                c = RoundWeapon(self, roundTool)
                self.__categoriseTool(c)
                self.roundWeapons.append(c)
            
            # attention je ne copie pas les actions
            self.actionsStack = leek.actionsStack.copy()
            self.simulatedActions = leek.simulatedActions.copy()

        else:
            #creation normale

            self.combatState = 0
            self.moveState = 0
            self.roundTools = {}
            self.roundWeapons = []
            self.roundChips = []
            self.appliedEffectByCategories = {}
            for category in BoardEffect.Category:
                self.appliedEffectByCategories[category] = {}
            pass # TODO: la suite

    ##
    # __categoriseTool
    ##
    def __categoriseTool(self, roundTool:RoundTool):
        self.roundTools[roundTool.id] = roundTool
        tool:Tool = roundTool.tool
        for category in tool.categories:
            self.toolsByCategory[category].append(roundTool)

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
    # cas d un clonage
    @overload
    def __init__(self, roundObj:"Round", leek:RoundEnemy) -> None: ...
    # cas premier tour
    @overload
    def __init__(self, roundObj:"Round", leek:BoardEnemy) -> None: ...
    # cas normal
    @overload
    def __init__(self, roundObj:"Round", leek:BoardEnemy, myInter:list[InterCellInfo], centerInter:list[InterCellInfo], previousRoundEnemy:RoundEnemy) -> None: ...

    def __init__(self, roundObj:"Round", leek:BoardEnemy|RoundEnemy, myInter:list[InterCellInfo]|None = None, centerInter:list[InterCellInfo]|None = None, previousRoundEnemy:RoundEnemy|None = None):
        super().__init__(roundObj, leek)
        # si c est un clonage ou le premier tour on a rien a faire tout est fait dans super
        if previousRoundEnemy is not None and myInter is not None and centerInter is not None:

            # on met a jour le comportement de l enemy a partir de son etat precedent
            if previousRoundEnemy.currentCellId == self.currentCellId:
                self.moveState = RoundLeek.MoveState.NO_MOVE
            else:
                d1:int = myInter[self.currentCellId].distance
                d2:int = myInter[previousRoundEnemy.currentCellId].distance
                if d1 < d2:
                    self.moveState = RoundLeek.MoveState.APPROACH
                else:
                    self.moveState = RoundLeek.MoveState.ESCAPE
                d1 = centerInter[self.currentCellId].distance
                d2 = centerInter[previousRoundEnemy.currentCellId].distance
                if d1 > d2:
                    self.moveState += RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState += RoundLeek.MoveState.CENTER
            
            if previousRoundEnemy.midLife < self.midLife: self.combatState += RoundLeek.CombatState.HEAL
            elif previousRoundEnemy.midLife > self.midLife: self.combatState += RoundLeek.CombatState.ATTACKED
            if self.appliedEffectByCategories[BoardEffect.Category.PROTECTION]: self.combatState += RoundLeek.CombatState.PROTECT
            if self.appliedEffectByCategories[BoardEffect.Category.BUFF]: self.combatState += RoundLeek.CombatState.BUFF
            if self.appliedEffectByCategories[BoardEffect.Category.DAMAGE]: self.combatState += RoundLeek.CombatState.DAMAGED
            if self.appliedEffectByCategories[BoardEffect.Category.DEBUFF]: self.combatState += RoundLeek.CombatState.DEBUFF #TODO: gerer les debuff qui ne sont pas gerer par la category DEBUFF normale


#############################################################################
# RoundMe
#############################################################################
class RoundMe(RoundLeek):

    relativeCenterCellId:int
    pathToCenter:list[int]

    ##
    # __init__
    ##
    # cas d un clonage
    @overload
    def __init__(self, roundObj:"Round", leek:RoundMe) -> None: ...
    # cas premier tour
    @overload
    def __init__(self, roundObj:"Round", leek:BoardMe) -> None: ...
    # cas normal
    @overload
    def __init__(self, roundObj:"Round", leek:BoardMe, centerInter:list[InterCellInfo], previousRoundMe:RoundMe, prevPreviousRoundMe:RoundMe) -> None: ...

    def __init__(self, roundObj:"Round", leek:BoardMe|RoundMe, centerInter:list[InterCellInfo]|None = None, previousRoundMe:RoundMe|None = None, prevPreviousRoundMe:RoundMe|None = None):
        super().__init__(roundObj, leek)
        if isinstance(leek, RoundMe):
            # clonage
            self.relativeCenterCellId = leek.relativeCenterCellId
            self.pathToCenter = leek.pathToCenter.copy()
        else:
            # premier tour ou cas normal
            self.relativeCenterCellId = -1
            self.pathToCenter = []
        if previousRoundMe is not None and centerInter is not None and prevPreviousRoundMe is not None:
            if previousRoundMe.midLife < self.midLife: self.combatState += RoundLeek.CombatState.HEAL
            elif previousRoundMe.midLife > self.midLife: self.combatState += RoundLeek.CombatState.ATTACKED
            if self.appliedEffectByCategories[BoardEffect.Category.PROTECTION]: self.combatState += RoundLeek.CombatState.PROTECT
            if self.appliedEffectByCategories[BoardEffect.Category.BUFF]: self.combatState += RoundLeek.CombatState.BUFF
            if self.appliedEffectByCategories[BoardEffect.Category.DAMAGE]: self.combatState += RoundLeek.CombatState.DAMAGED
            if self.appliedEffectByCategories[BoardEffect.Category.DEBUFF]: self.combatState += RoundLeek.CombatState.DEBUFF #TODO: gerer les debuff qui ne sont pas gerer par la category DEBUFF normale

            # previousRoundMe = etat a la fin du tour precedent
            # prevPreviousRoundMe = etat au debut du tour precedent
            if prevPreviousRoundMe.currentCellId == self.currentCellId: 
                self.moveState = RoundLeek.MoveState.NO_MOVE
            else:
                d1 = centerInter[self.currentCellId].distance
                d2 = centerInter[prevPreviousRoundMe.currentCellId].distance
                if d1 > d2:
                    self.moveState += RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState += RoundLeek.MoveState.CENTER