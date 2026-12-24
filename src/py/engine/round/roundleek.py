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
from ..utils import dictpush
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
    roundWeapon:RoundWeapon|None
    roundWeapons:dict[int,RoundWeapon]
    roundChips:dict[int,RoundChip]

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
    roundToolsByCategory:dict[BoardEffect.Category,list[RoundTool]]

    ##
    # __init__
    ##
    def __init__(self, roundObj:"Round", leek:BoardLeek|RoundLeek):
        """constructeur
            @param roundObj : le round auquel appartient le leekRound
            @param leek :
                - si c est un BoardLeek : cree le RoundLeek correspondant
                - si c est un RoundLeek : clone le RoundLeek
        """
        self.id = leek.id
        self.roundObj = roundObj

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
            self.moveState = leek.moveState
            self.combatState = leek.combatState
            self.appliedEffectByCategories = deepcopy(leek.appliedEffectByCategories)
            # TODO: quel est le plus rapide ? deepcopy ou la liste ci-dessous ? 
            # {cat: {k: [eff[:] for eff in v] for k, v in effects.items()} for cat, effects in leek.appliedEffectByCategories.items()}
            self.roundWeapons = {}
            self.roundChips = {}
            self.roundToolsByCategory = {}
            for category in BoardEffect.Category:
                self.roundToolsByCategory[category] = []
            for roundTool in leek.roundChips.values():
                c:RoundChip = RoundChip(self, roundTool)
                for category in c.tool.categories:
                    self.roundToolsByCategory[category].append(c)
                self.roundChips[c.id] = c
            for roundTool in leek.roundWeapons.values():
                w:RoundWeapon = RoundWeapon(self, roundTool)
                for category in w.tool.categories:
                    self.roundToolsByCategory[category].append(w)
                self.roundWeapons[w.id] = w
            if leek.roundWeapon is None : self.roundWeapon = None
            else: self.roundWeapon = self.roundWeapons[leek.roundWeapon.id]
            
            # attention je ne copie pas les actions, je ne copie que la liste
            self.actionsStack = leek.actionsStack.copy()
            self.simulatedActions = leek.simulatedActions.copy()

        else:
            #creation normale           
            self.leek = leek
            self.moveState = 0
            self.combatState = 0
            self.update()

    ##
    # update
    ##
    def update(self):
        self.appliedEffectByCategories = {}
        self.roundToolsByCategory = {}
        for category in BoardEffect.Category:
            self.appliedEffectByCategories[category] = {}
            self.roundToolsByCategory[category] = []
        self.roundWeapons = {}
        self.roundChips = {}
        ent:Entity = self.leek.entity

        self.minTP = self.maxTP = self.midTP = ent.tp
        self.maxTotalLife = self.minTotalLife = self.midTotalLife = ent.maxLife
        self.maxLife = self.midLife = self.minLife = ent.life
        self.minResistance = self.maxResistance = self.midResistance = ent.resistance
        self.minAgility = self.maxAgility = self.midAgility = ent.agility
        self.minStrength = self.maxStrength = self.midStrength = ent.strength
        self.minMagic = self.maxMagic = self.midMagic = ent.magic
        self.minScience = self.maxScience = self.midScience = ent.science
        self.minWisdom = self.maxWisdom = self.midWisdom = ent.wisdom
        self.minAbsoluteShield = self.maxAbsoluteShield = self.midAbsoluteShield = ent.absoluteShield
        self.minRelativeShield = self.maxRelativeShield = self.midRelativeShield = ent.relativeShield
        self.minDmgReturn = self.maxDmgReturn = self.midDmgReturn = ent.damageReturn
        self.minMP = self.maxMP = self.midMP = ent.mp
        self.minPower = self.maxPower = self.midPower = ent.power
        self.maxInjury = self.midInjury = self.minInjury = 0
        self.maxAOERange = 0

        self.currentCellId = ent.cell.id
        
        for effect in ent.effects:
            type:int = effect.type
            dictpush(self.appliedEffectByCategories[BoardEffect.TYPE_TRANSLATOR[type][1]], type, effect.raw)

        for chipTool in self.leek.chipTools.values():
            c:RoundChip = RoundChip(self, chipTool)
            for category in c.tool.categories:
                    self.roundToolsByCategory[category].append(c)
            self.roundChips[c.id] = c
        for weaponTool in self.leek.weaponTools.values():
            w:RoundWeapon = RoundWeapon(self, weaponTool)
            for category in w.tool.categories:
                    self.roundToolsByCategory[category].append(w)
            self.roundWeapons[w.id] = w

        if ent.weapon:
            self.roundWeapon = self.roundWeapons[ent.weapon.id]
        else:
            self.roundWeapon = None
        
        self.actionsStack = []
        self.simulatedActions = []

        # les states ne sont pas mis a jour. TODO: faut il mettre a jour les states ?
        # self.moveState   = 0
        # self.combatState = 0

    ##
    # __str__
    ##
    def __str__(self) -> str:
        return f"{self.__class__.__name__}: {self.id}"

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
                    self.moveState |= RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState |= RoundLeek.MoveState.CENTER
            
            if previousRoundEnemy.midLife < self.midLife: self.combatState |= RoundLeek.CombatState.HEAL
            elif previousRoundEnemy.midLife > self.midLife: self.combatState |= RoundLeek.CombatState.ATTACKED
            if self.appliedEffectByCategories[BoardEffect.Category.PROTECTION]: self.combatState |= RoundLeek.CombatState.PROTECT
            if self.appliedEffectByCategories[BoardEffect.Category.BUFF]: self.combatState |= RoundLeek.CombatState.BUFF
            if self.appliedEffectByCategories[BoardEffect.Category.DAMAGE]: self.combatState |= RoundLeek.CombatState.DAMAGED
            if self.appliedEffectByCategories[BoardEffect.Category.DEBUFF]: self.combatState |= RoundLeek.CombatState.DEBUFF #TODO: gerer les debuff qui ne sont pas gerer par la category DEBUFF normale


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