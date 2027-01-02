# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Caractéristique qui peuvent changer pendant un tour de je pour un poireau."""

from __future__ import annotations

from abc import ABC
from enum import IntFlag
from typing import TYPE_CHECKING, overload

from .action import Action, MoveAction, UseWeaponAction
from .boardeffect import BoardEffect
from .functions import dictpush
from .roundtool import RoundChip, RoundTool, RoundWeapon

if TYPE_CHECKING:
    from .boardcell import BoardCell, InterCellInfo
    from .boardleek import BoardAlly, BoardEnemy, BoardLeek, BoardMe
    from .round import Round


########################################################################################
# RoundLeek
########################################################################################
class RoundLeek(ABC):
    """Un poireau Générique abstrait pour les RoundMe, RoundAlly et RoundEnemy."""

    class MoveState(IntFlag):
        """Que fait le poireau comme mouvement, par rapport a moi et au centre.

        UNKNOWN  = 0  #
        NO_MOVE  = 1  # le poireau n a pas bouger entre les 2 tour
        APPROACH = 2  # le poireau s est approche de nous
        ESCAPE   = 4  # le poireau s est eloigne de nous
        CENTER   = 8  # le poireau s est approche du centre
        DECENTER = 16 # le poireau s est eloigne du centre
        """
        UNKNOWN  = 0
        NO_MOVE  = 1
        APPROACH = 2
        ESCAPE   = 4
        CENTER   = 8
        DECENTER = 16

    class CombatState(IntFlag):
        """Que fais le poireau quand ce n'est pas mon tour.

        UNKNOWN  = 0  #
        PROTECT  = 1  # le poireau se protege
        BUFF     = 2  # le poireau a un buff
        DEBUFF   = 4  # le poireau a un debuff
        ATTACKED = 8  # le poireau a ete attaque par un autre poireau
        DAMAGED  = 16 # le poireau a des domages sur la duree (poison)
        HEAL     = 32 # le poireau s est soigne
        """
        UNKNOWN  = 0
        PROTECT  = 1
        BUFF     = 2
        DEBUFF   = 4
        ATTACKED = 8
        DAMAGED  = 16
        HEAL     = 32

    entity: Me | Entity
    roundObj:Round
    boardLeek:BoardLeek
    currentCell:Cell
    # TODO: ajouter currentCellId pour les moveTowardUpdates
    roundWeapon:RoundWeapon | None
    roundWeapons:dict[Weapon,RoundWeapon]
    roundChips:dict[Chip,RoundChip]

    actionsStack:list[Action]
    simulatedActions:list[Action]

    moveState:int
    combatState:int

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

    appliedEffectByCategories:dict[BoardEffect.Category,
                                   dict[int,list[list[int | bool]]]]
    roundToolsByCategory:dict[BoardEffect.Category,list[RoundTool]]

    ##
    # __init__
    ##
    def __init__(self, roundObj:Round, leek:BoardLeek | RoundLeek) -> None:
        """Constructeur.

        Args:
            roundObj : le round auquel appartient le leekRound
            leek :
                - si c est un BoardLeek : cree le RoundLeek correspondant
                - si c est un RoundLeek : clone le RoundLeek
        """
        self.roundObj = roundObj
        self.entity = leek.entity
        if isinstance(leek, RoundLeek):
            # clonage
            # peut etre tout remplacer par un deepcopy ?
            self.boardLeek = leek.boardLeek
            self.minTP = leek.minTP
            self.maxTP = leek.maxTP
            self.midTP = leek.midTP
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

            self.currentCell = leek.currentCell
            self.moveState = leek.moveState
            self.combatState = leek.combatState
            self.appliedEffectByCategories = {
                cat: {
                    k: [eff[:] for eff in v]
                    for k, v in effects.items()
                }
                for cat, effects in leek.appliedEffectByCategories.items()
            }
            self.roundWeapons = {}
            self.roundChips = {}
            self.roundToolsByCategory = {}
            for category in BoardEffect.Category:
                self.roundToolsByCategory[category] = []
            for roundTool in leek.roundChips.values():
                c:RoundChip = RoundChip(self, roundTool)
                for category in c.tool.categories:
                    self.roundToolsByCategory[category].append(c)
                self.roundChips[c.item] = c
            for roundTool in leek.roundWeapons.values():
                w:RoundWeapon = RoundWeapon(self, roundTool)
                for category in w.tool.categories:
                    self.roundToolsByCategory[category].append(w)
                self.roundWeapons[w.item] = w
            if leek.roundWeapon is None:
                self.roundWeapon = None
            else:
                self.roundWeapon = self.roundWeapons[leek.roundWeapon.item]

            # attention je ne copie pas les actions, je ne copie que la liste
            # car les actions ne contienne que des elements Final
            # ils ne dispose pas de lien avec vers le parent
            self.actionsStack = leek.actionsStack.copy()
            self.simulatedActions = leek.simulatedActions.copy()

        else:
            # creation normale
            self.boardLeek = leek
            self.moveState = 0
            self.combatState = 0
            self.update()

    ##
    # update
    ##
    def update(self) -> None:
        """Mes a jour un leek.

        - recalcule les stats min/max/mid
        - recalcule les effets appliques
        - recalcule les outils du poireau
        - recalcule l arme du poireau
        - ne recalcule pas les les moveState et combatState.
        """
        self.appliedEffectByCategories = {}
        self.roundToolsByCategory = {}
        for category in BoardEffect.Category:
            self.appliedEffectByCategories[category] = {}
            self.roundToolsByCategory[category] = []
        self.roundWeapons = {}
        self.roundChips = {}
        ent:Entity = self.entity

        self.minTP = self.maxTP = self.midTP = ent.tp
        self.maxTotalLife = self.minTotalLife = self.midTotalLife = ent.maxLife
        self.maxLife = self.midLife = self.minLife = ent.life
        self.minResistance = self.maxResistance = self.midResistance = ent.resistance
        self.minAgility = self.maxAgility = self.midAgility = ent.agility
        self.minStrength = self.maxStrength = self.midStrength = ent.strength
        self.minMagic = self.maxMagic = self.midMagic = ent.magic
        self.minScience = self.maxScience = self.midScience = ent.science
        self.minWisdom = self.maxWisdom = self.midWisdom = ent.wisdom
        self.minAbsoluteShield = self.maxAbsoluteShield = self.midAbsoluteShield = ent.absoluteShield  # ruff: ignore[line-too-long]
        self.minRelativeShield = self.maxRelativeShield = self.midRelativeShield = ent.relativeShield  # ruff: ignore[line-too-long]
        self.minDmgReturn = self.maxDmgReturn = self.midDmgReturn = ent.damageReturn
        self.minMP = self.maxMP = self.midMP = ent.mp
        self.minPower = self.maxPower = self.midPower = ent.power
        self.maxInjury = self.midInjury = self.minInjury = 0
        self.maxAOERange = 0

        self.currentCell = ent.cell

        for effect in ent.effects:
            effectType:int = effect.type
            dictpush(self.appliedEffectByCategories[
                BoardEffect.TYPE_TRANSLATOR[effectType][1]], effectType, effect.raw)

        for chipTool in self.boardLeek.chipTools.values():
            c:RoundChip = RoundChip(self, chipTool)
            for category in c.tool.categories:
                self.roundToolsByCategory[category].append(c)
            self.roundChips[c.item] = c
        for weaponTool in self.boardLeek.weaponTools.values():
            w:RoundWeapon = RoundWeapon(self, weaponTool)
            for category in w.tool.categories:
                self.roundToolsByCategory[category].append(w)
            self.roundWeapons[w.item] = w

        if ent.weapon:
            self.roundWeapon = self.roundWeapons[ent.weapon]
        else:
            self.roundWeapon = None

        self.actionsStack = []
        self.simulatedActions = []

        # les states ne sont pas mis a jour. TODO: faut il mettre a jour les states ?
        # self.moveState   = 0
        # self.combatState = 0

    ##
    # _updateComBatState
    ##
    def _updateCombatState(self, previousRoundLeek:RoundLeek) -> None:
        """Met a jour le combatState du poireau a partir de son etat precedent.

        Args:
            previousRoundLeek : l etat du poireau a la fin du tour precedent
        """
        if previousRoundLeek.midLife < self.midLife:
            self.combatState |= RoundLeek.CombatState.HEAL
        elif previousRoundLeek.midLife > self.midLife:
            self.combatState |= RoundLeek.CombatState.ATTACKED
        if self.appliedEffectByCategories[BoardEffect.Category.PROTECTION]:
            self.combatState |= RoundLeek.CombatState.PROTECT
        if self.appliedEffectByCategories[BoardEffect.Category.BUFF]:
            self.combatState |= RoundLeek.CombatState.BUFF
        if self.appliedEffectByCategories[BoardEffect.Category.DAMAGE]:
            self.combatState |= RoundLeek.CombatState.DAMAGED
        if self.appliedEffectByCategories[BoardEffect.Category.DEBUFF]:
            self.combatState |= RoundLeek.CombatState.DEBUFF
            # TODO: gerer les debuff qui ne sont pas gerer par la category DEBUFF normal

    ##
    # simulateMoveToward
    ##
    def simulateMoveToward(self, cell:Cell, usedMP:int) -> None:
        """Simule un déplacement d un poireau sans faire d'update."""
        self.roundObj.roundLeeksOnCell[self.currentCell.id] = None
        self.minMP -= usedMP
        self.maxMP -= usedMP
        self.midMP -= usedMP
        self.currentCell = cell
        self.roundObj.roundLeeksOnCell[cell.id] = self

    ##
    # simulateActions
    ##
    def simulateActions(self) -> None:
        """Simule les actions dans actionsStack et ne fait pas d'update."""
        for a in self.actionsStack:
            a.simulate()
            self.simulatedActions.append(a)
        self.actionsStack = []

    ##
    # addMoveAction
    ##
    def addMoveAction(self,targetCell:Cell, usedMP:int) -> None:
        """Ajoute une action de deplacement dans la pile d action."""
        self.actionsStack.append(MoveAction(self, targetCell, usedMP))

    ##
    # addUseWeaponAction
    ##
    def addUseWeaponAction(self,targetCell:Cell) -> None:
        """Ajoute une action d utilisation d arme dans la pile d action."""
        self.actionsStack.append(UseWeaponAction(self, targetCell))

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.__class__.__name__}: {self.boardLeek.name}"


########################################################################################
# RoundAlly
########################################################################################
class RoundAlly(RoundLeek):
    """Caracteristiques variables d'un poireau allié pendant un tour de jeu."""

    ##
    # __init__
    ##
    def __init__(self, roundObj:Round, leek:BoardAlly | RoundAlly) -> None:
        """Constructeur.

        Args:
            roundObj : le round auquel appartient le leekRound
            leek :
                - si c est un BoardLeek : cree le RoundLeek correspondant
                - si c est un RoundLeek : clone le RoundLeek
        """
        super().__init__(roundObj, leek)


########################################################################################
# RoundEnemy
########################################################################################
class RoundEnemy(RoundLeek):
    """Caracteristiques variables d'un poireau enemy pendant un tour de jeu."""

    ##
    # __init__
    ##
    @overload
    def __init__(self, roundObj:Round, leek:RoundEnemy) -> None: ...
    """Cas Clonage."""
    @overload
    def __init__(self, roundObj:Round, leek:BoardEnemy) -> None: ...
    """Cas du premier tour."""
    @overload
    def __init__(self, roundObj:Round, leek:BoardEnemy,
                 myInter:list[InterCellInfo],
                 centerInter:list[InterCellInfo],
                 previousRoundEnemy:RoundEnemy) -> None: ...
    """Cas Normal."""

    def __init__(self,
                 roundObj:Round,
                 leek:BoardEnemy | RoundEnemy,
                 myInter:list[InterCellInfo] | None = None,
                 centerInter:list[InterCellInfo] | None = None,
                 previousRoundEnemy:RoundEnemy | None = None) -> None:
        """Constructeur."""
        super().__init__(roundObj, leek)
        # si c est un clonage ou le premier tour on a rien a faire tout est fait dans
        # super
        if (previousRoundEnemy is not None and
            myInter is not None and
            centerInter is not None):

            # on met a jour le comportement de l enemy a partir de son etat precedent
            if previousRoundEnemy.currentCell == self.currentCell:
                self.moveState = RoundLeek.MoveState.NO_MOVE
            else:
                d1:int = myInter[self.currentCell.id].distance
                d2:int = myInter[previousRoundEnemy.currentCell.id].distance
                if d1 < d2:
                    self.moveState = RoundLeek.MoveState.APPROACH
                elif d1 > d2:
                    self.moveState = RoundLeek.MoveState.ESCAPE
                d1 = centerInter[self.currentCell.id].distance
                d2 = centerInter[previousRoundEnemy.currentCell.id].distance
                if d1 > d2:
                    self.moveState |= RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState |= RoundLeek.MoveState.CENTER

            self._updateCombatState(previousRoundEnemy)


#############################################################################
# RoundMe
#############################################################################
class RoundMe(RoundLeek):
    """Caracteristiques variables de mon poireau pendant un tour de jeu."""

    __relativeCenterCell:Cell | None
    __pathToCenter:list[Cell]
    entity:Me  # pyright: ignore[reportIncompatibleVariableOverride]

    ##
    # __init__
    ##
    @overload
    def __init__(self, roundObj:Round, leek:RoundMe) -> None: ...
    """Cas Clonage."""
    @overload
    def __init__(self, roundObj:Round, leek:BoardMe) -> None: ...
    """Cas du premier tour."""
    @overload
    def __init__(self, roundObj:Round, leek:BoardMe,
                 centerInter:list[InterCellInfo],
                 previousRoundMe:RoundMe,
                 prevPreviousRoundMe:RoundMe) -> None: ...
    """Cas Normal."""

    def __init__(self,
                 roundObj:Round,
                 leek:BoardMe | RoundMe,
                 centerInter:list[InterCellInfo] | None = None,
                 previousRoundMe:RoundMe | None = None,
                 prevPreviousRoundMe:RoundMe | None = None) -> None:
        """Constructeur."""
        super().__init__(roundObj, leek)
        if isinstance(leek, RoundMe):
            # clonage
            self.__relativeCenterCell = leek.__relativeCenterCell  # ruff: ignore[private-member-access]
            self.__pathToCenter = leek.__pathToCenter.copy()  # ruff: ignore[private-member-access]
        else:
            # premier tour ou cas normal
            self.__relativeCenterCell = None
            self.__pathToCenter = []
        if (previousRoundMe is not None and
            centerInter is not None and
            prevPreviousRoundMe is not None):
            self._updateCombatState(previousRoundMe)

            # previousRoundMe = etat a la fin du tour precedent
            # prevPreviousRoundMe = etat au debut du tour precedent
            if prevPreviousRoundMe.currentCell == self.currentCell:
                self.moveState = RoundLeek.MoveState.NO_MOVE
            else:
                d1 = centerInter[self.currentCell.id].distance
                d2 = centerInter[prevPreviousRoundMe.currentCell.id].distance
                if d1 > d2:
                    self.moveState |= RoundLeek.MoveState.DECENTER
                elif d1 < d2:
                    self.moveState |= RoundLeek.MoveState.CENTER

    ##
    # moveTowardUpdate
    ##
    def moveTowardUpdate(self, cell:Cell) -> None:
        """Racourcis pour moveToward + update du round.

        Attention on ne verifie pas qu'on a assez de MP pour le faire
        """
        self.roundObj.roundLeeksOnCell[self.currentCell.id] = None
        mp:int = self.entity.moveToward(cell)
        self.minMP -= mp
        self.maxMP -= mp
        self.midMP -= mp
        self.currentCell = self.entity.cell
        self.roundObj.roundLeeksOnCell[self.currentCell.id] = self

    ##
    # executeSimulatedActions
    ##
    def executeSimulatedActions(self) -> None:
        """Execute les actions dans simulatedActions et fait un update du round."""
        from .board import Board  # ruff: ignore[import-outside-top-level]
        for a in self.simulatedActions:
            a.execute()
            if Fight.getAliveEnemiesCount() <= 0:
                break
        Board.currentRound.update()
        # ca vide la simulatedActions du realRound mais pas celle de la simulation si
        # self.roundObj est une simulation
        # ca vide aussi l actionStack du realRound seulement

    ##
    # executeSimulatedActions
    ##
    def executeAllActions(self) -> None:
        """Execute les actions dans simulatedActions et actionsStack.

        Fait un update du current round.
        """
        from .board import Board  # ruff: ignore[import-outside-top-level]
        for a in self.simulatedActions:
            a.execute()
            if Fight.getAliveEnemiesCount() <= 0:
                Board.currentRound.update()
                return
        for a in self.actionsStack:
            a.execute()
            if Fight.getAliveEnemiesCount() <= 0:
                break
        Board.currentRound.update()
        # ca vide la simulatedActions du realRound mais pas celle de la simulation si
        # self.roundObj est une simulation
        # ca vide aussi l actionStack du realRound seulement

    ##
    # getRelativeCenter
    ##
    def getRelativeCenter(self) -> Cell | None:
        """Retourne la cellule accessible la plus proche du centre.

        Returns:
            La cellule ou None si il n'en trouve pas
        """
        if self.__relativeCenterCell is not None:
            return self.__relativeCenterCell
        from .board import Board  # ruff: ignore[import-outside-top-level]
        if not Board.centerBoardCell.isDeadEnd:
            self.__pathToCenter = self.currentCell.path(Board.centerBoardCell.cell)
        if self.__pathToCenter:
            self.__relativeCenterCell = Board.centerBoardCell.cell
            return self.__relativeCenterCell
        trajectoryToCenter: list[BoardCell] = Board.boardCells[
            self.currentCell.id
        ].getTrajectory(Board.centerBoardCell)
        finalCell:BoardCell
        while trajectoryToCenter:
            finalCell = trajectoryToCenter.pop()
            if not finalCell.isDeadEnd:
                self.__pathToCenter = self.currentCell.path(finalCell.cell)
                if self.__pathToCenter:
                    self.__relativeCenterCell = finalCell.cell
                    break
        return self.__relativeCenterCell
