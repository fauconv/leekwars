# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsulation d un effet d'un tool."""

from __future__ import annotations

from typing import TYPE_CHECKING

from .effectfunctionsmixin import EffectFunctionsMixin

if TYPE_CHECKING:
    from .boardleek import BoardLeek
    from .roundleek import RoundLeek
    from .tool import Tool


########################################################################################
# BoardEffect
########################################################################################
class BoardEffect(EffectFunctionsMixin):
    """Encapsule Feature."""

    category:EffectFunctionsMixin.Category
    minEffect:int
    maxEffect:int
    midEffect:int
    turns:int
    targetAllie:bool
    targetCaster:bool
    targetSummon:bool
    targetNonSummon:bool
    targetEnemy:bool
    modMulti:bool
    modNoRep:bool
    modOnCast:bool
    modStack:bool
    modIred:bool
    feature:Feature

    simulateUseFunction:str

    owner:Tool

    ##
    # __init__
    # effectArray : [0:type, 1:min, 2:max, 3:turns, 4:targets, 5:modifiers]
    ##
    def __init__(self, effectArray:Feature, owner:Tool) -> None:
        """Constructeur de la classe BoardEffect."""
        self.owner = owner
        (self.effectType,
         self.minEffect,
         self.maxEffect,
         self.turns,
         targets,
         modifiers) = effectArray.raw
        if self.effectType >= len(self.TYPE_TRANSLATOR):
            Debug.log(f"BoardEffect.__init__: type ({self.effectType}) inconnu",
                      Color.RED)
            Registers.set(f"type ({self.effectType}) inconnu",
                          "BoardEffect.__init__")
            self.effectType = 0
        self.category = self.TYPE_TRANSLATOR[self.effectType][1]
        self.simulateUseFunction = self.TYPE_TRANSLATOR[self.effectType][2]
        self.midEffect = round((self.minEffect + self.maxEffect) / 2)
        self.targetAllie     = (targets & Effect.Target.ALLIES) > 0
        self.targetCaster    = (targets & Effect.Target.CASTER) > 0
        self.targetEnemy     = (targets & Effect.Target.ENEMIES) > 0
        self.targetNonSummon = (targets & Effect.Target.NON_SUMMONS) > 0
        self.targetSummon    = (targets & Effect.Target.SUMMONS) > 0
        self.modIred   = (modifiers & Effect.Modifier.IRREDUCTIBLE) > 0
        self.modMulti  = (modifiers & Effect.Modifier.MULTIPLIED_BY_TARGETS) > 0
        self.modNoRep  = (modifiers & Effect.Modifier.NOT_REPLACEABLE) > 0
        self.modOnCast = (modifiers & Effect.Modifier.ON_CASTER) > 0
        self.modStack  = (modifiers & Effect.Modifier.STACKABLE) > 0
        self.feature = effectArray

    ##
    # simulateUse
    ##
    def simulateUse(self,
                    shooter:RoundLeek,
                    target:RoundLeek,
                    AoE:float,
                    nbTargets:int,
                    midCriticalLuck:float) -> None:
        """Calcul les nouvelles caracteristique du shooter et de la target."""
        targetLeek:BoardLeek = target.boardLeek
        shooterLeek:BoardLeek = shooter.boardLeek
        if ((targetLeek.isAllie and shooterLeek.isAllie and not self.targetAllie) or  # ruff: ignore[too-many-boolean-expressions]
            (targetLeek.isEnemy and shooterLeek.isEnemy and not self.targetAllie) or
            (targetLeek.isEnemy and shooterLeek.isAllie and not self.targetEnemy) or
            (targetLeek.isAllie and shooterLeek.isEnemy and not self.targetEnemy) or
            (targetLeek.isSummon and not self.targetSummon) or
            (not targetLeek.isSummon and not self.targetNonSummon) or
            (self.modNoRep and
             self.effectType in target.appliedEffectByCategories[self.category]) or
            (shooter.entity == target.entity and not self.targetCaster)):
            return

        if self.modMulti:
            AoE *= nbTargets

        self.tmpMidCriticalLuck = midCriticalLuck
        match midCriticalLuck:
            case 1.0:
                self.tmpMinEffect = self.minEffect * AoE * Fight.CRITICAL_FACTOR
                self.tmpMaxEffect = self.maxEffect * AoE * Fight.CRITICAL_FACTOR
                self.tmpMidEffect = self.midEffect * AoE * Fight.CRITICAL_FACTOR
            case 0.0:
                self.tmpMinEffect = self.minEffect * AoE
                self.tmpMaxEffect = self.maxEffect * AoE
                self.tmpMidEffect = self.midEffect * AoE
            case _:
                self.tmpMinEffect = self.minEffect * AoE
                self.tmpMaxEffect = self.maxEffect * AoE * Fight.CRITICAL_FACTOR
                self.tmpMidEffect = (self.midEffect * AoE *
                                     (1.0 + midCriticalLuck *
                                      (Fight.CRITICAL_FACTOR - 1.0)))

        getattr(self, self.simulateUseFunction)(shooter,target)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.TYPE_TRANSLATOR[self.effectType][0]}: {self.category} min:{self.minEffect} max:{self.maxEffect} mid:{self.midEffect}"  # ruff: ignore[line-too-long]
