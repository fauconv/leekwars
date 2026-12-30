# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsulation d un effet d'un tool."""

from __future__ import annotations

from enum import StrEnum
from typing import TYPE_CHECKING, Final, Self

if TYPE_CHECKING:
    from .round.roundleek import RoundLeek
    from .boardleek import BoardLeek


########################################################################################
# BoardEffect
########################################################################################
class BoardEffect:
    """Encapsule Feature."""

    class Category(StrEnum):
        """Enumeration des categories d effets."""
        DAMAGE     = "CategoryDAMAGE"
        PROTECTION = "CategoryPROTECTION"
        HEAL       = "CategoryHEAL"
        MP_BUFF    = "CategoryMP_BUFF"
        BUFF       = "CategoryBUFF"
        DEBUFF     = "CategoryDEBUFF"
        BULB       = "CategoryBULB"
        MOVE       = "CategoryMOVE"
        OTHER      = "CategoryOTHER"

    TYPE_TRANSLATOR: Final[tuple[tuple[str, BoardEffect.Category, str], ...]] = (
        ("Effect.UNKNOWN",Category.OTHER,"effectDefault"),
        ("Effect.DAMAGE",Category.DAMAGE,"EffectDamage"),
        ("Effect.HEAL",Category.HEAL,"EffectHeal"),
        ("Effect.BUFF_STRENGTH",Category.BUFF,"EffectBuffStrength"),
        ("Effect.RAW_BUFF_AGILITY",Category.BUFF,"EffectRawBuffAgility"),
        ("Effect.RELATIVE_SHIELD",Category.PROTECTION,"EffectRelativeShield"),
        ("Effect.ABSOLUTE_SHIELD",Category.PROTECTION,"EffectAbsoluteShield"),
        ("Effect.BUFF_MP",Category.MP_BUFF,"EffectBuffMP"),
        ("Effect.BUFF_TP",Category.BUFF,"EffectBuffTP"),
        ("Effect.DEBUFF",Category.OTHER,"EffectDefault"),  # TODO: Effect.DEBUFF
        ("Effect.TELEPORT",Category.MOVE,"EffectDefault"),
        ("Effect.INVERT",Category.MOVE,"EffectDefault"),
        ("Effect.BOOST_MAX_LIFE",Category.BUFF,"EffectBoostMaxLife"),
        ("Effect.POISON",Category.DAMAGE,"EffectPoison"),
        ("Effect.SUMMON",Category.BULB,"EffectDefault"),
        ("Effect.RESURRECT",Category.OTHER,"EffectDefault"),
        ("Effect.KILL",Category.DAMAGE,"EffectKill"),
        ("Effect.SHACKLE_MP",Category.DEBUFF,"EffectShackleMP"),
        ("Effect.SHACKLE_TP",Category.DEBUFF,"EffectShackleTP"),
        ("Effect.SHACKLE_STRENGTH",Category.DEBUFF,"EffectShackleStrength"),
        ("Effect.DAMAGE_RETURN",Category.BUFF,"EffectDamageReturn"),
        ("Effect.BUFF_RESISTANCE",Category.BUFF,"EffectBuffResistance"),
        ("Effect.BUFF_WISDOM",Category.BUFF,"EffectBuffWisdom"),
        ("Effect.ANTIDOTE",Category.OTHER,"EffectDefault"),
        ("Effect.SHACKLE_MAGIC",Category.DEBUFF,"EffectShackleMagic"),
        ("Effect.AFTEREFFECT",Category.DAMAGE,"EffectAfterEffect"),
        ("Effect.VULNERABILITY",Category.DEBUFF,"EffectVulnerability"),
        ("Effect.ABSOLUTE_VULNERABILITY",Category.DEBUFF,"EffectAbsoluteVulnerability"),
        ("Effect.LIFE_DAMAGE",Category.DAMAGE,"EffectLifeDamage"),
        ("Effect.STEAL_ABSOLUTE_SHIELD",Category.OTHER,"EffectDefault"),  # TODO: effect
        ("Effect.NOVA_DAMAGE",Category.BUFF,"EffectNovaDamage"),
        ("Effect.RAW_BUFF_MP",Category.MP_BUFF,"EffectRawBuffMP"),
        ("Effect.RAW_BUFF_TP",Category.BUFF,"EffectRawBuffTP"),
        ("Effect.POISON_TO_SCIENCE",Category.OTHER,"EffectDefault"),
        ("Effect.DAMAGE_TO_ABSOLUTE_SHIELD",Category.OTHER,"EffectDefault"),
        ("Effect.DAMAGE_TO_STRENGTH",Category.OTHER,"EffectDefault"),
        ("Effect.NOVA_DAMAGE_TO_MAGIC",Category.OTHER,"EffectDefault"),
        ("Effect.RAW_ABSOLUTE_SHIELD",Category.PROTECTION,"EffectRawAbsoluteShield"),
        ("Effect.RAW_BUFF_STRENGTH",Category.BUFF,"EffectRawBuffStrength"),
        ("Effect.RAW_BUFF_MAGIC",Category.BUFF,"EffectRawBuffMagic"),
        ("Effect.RAW_BUFF_SCIENCE",Category.BUFF,"EffectRawBuffScience"),
        ("Effect.BUFF_AGILITY",Category.BUFF,"EffectBuffAgility"),
        ("Effect.RAW_BUFF_RESISTANCE",Category.BUFF,"EffectRawBuffResistance"),
        ("Effect.PROPAGATION",Category.OTHER,"EffectDefault"),
        ("Effect.RAW_BUFF_WISDOM",Category.BUFF,"EffectRawBuffWisdom"),
        ("Effect.NOVA_VITALITY",Category.BUFF,"EffectNovaVitality"),
        ("Effect.ATTRACT",Category.MOVE,"EffectDefault"),
        ("Effect.SHACKLE_AGILITY",Category.DEBUFF,"EffectShackleAgility"),
        ("Effect.SHACKLE_WISDOM",Category.DEBUFF,"EffectShackleWisdom"),
        ("Effect.REMOVE_SHACKLES",Category.OTHER,"EffectDefault"),
        ("Effect.MOVED_TO_MP",Category.OTHER,"EffectDefault"),
        ("Effect.PUSH",Category.MOVE,"EffectDefault"),
        ("Effect.RAW_BUFF_POWER",Category.BUFF,"EffectRawBuffPower"),
        ("Effect.REPEL",Category.OTHER,"EffectDefault"),
        ("Effect.RAW_RELATIVE_SHIELD",Category.PROTECTION,"EffectRawRelativeShield"),
        ("Effect.ALLY_KILLED_TO_AGILITY",Category.OTHER,"EffectDefault"),
        ("Effect.KILL_TO_TP",Category.OTHER,"EffectDefault"),
        ("Effect.RAW_HEAL",Category.HEAL,"EffectRawHeal"),
        ("Effect.CRITICAL_TO_HEAL",Category.OTHER,"EffectDefault"),
        ("Effect.ADD_STATE",Category.OTHER,"EffectDefault"),
        ("Effect.EXASPERATION", Category.OTHER,"EffectDefault"),
        ("Effect.STEAL_LIFE", Category.OTHER, "EffectDefault"),
        ("Effect.MULTIPLY_STATS",Category.OTHER,"EffectDefault"),
        ("Effect.DAMAGE_TO_RESISTANCE",Category.OTHER,"EffectDefault"),  # passif
        ("Effect.SUPERINFECTION",Category.OTHER,"EffectDefault"),
        ("Effect.RAW_SHACKLE_STRENGTH",Category.OTHER,"EffectDefault")
    )

    category:BoardEffect.Category
    effectType:int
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

    ##
    # checkData
    ##
    @classmethod
    def checkData(cls: type[Self]) -> None:
        """Verifie si tous les effets du jeu sont bien coder dans le moteur."""
        effectList:list[int] = Effect.getAll()
        for effectType in effectList:
            if effectType >= len(cls.TYPE_TRANSLATOR):
                Debug.log(f"BoardEffect.checkData: type ({effectType}) inconnu",
                          Color.RED)
                Registers.set(f"({effectType}) BoardEffect.checkData",
                              f"type ({effectType}) inconnu")
            else:
                Debug.log(cls.TYPE_TRANSLATOR[effectType][0])

    ##
    # __init__
    # effectArray : [0:type, 1:min, 2:max, 3:turns, 4:targets, 5:modifiers]
    ##
    def __init__(self, effectArray:Feature) -> None:
        """Constructeur de la classe BoardEffect."""
        (self.effectType,
         self.minEffect,
         self.maxEffect,
         self.turns,
         targets,
         modifiers) = effectArray.raw
        if self.effectType >= len(self.TYPE_TRANSLATOR):
            Debug.log(f"BoardEffect.__init__: type ({self.effectType}) inconnu",
                      Color.RED)
            Registers.set(f"({self.effectType}) BoardEffect.__init__",
                          f"type ({self.effectType}) inconnu")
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
    # simulateUse(owner, owner, 1.0, 1, midCriticalLuck)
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
        if (targetLeek.isAllie and shooterLeek.isAllie and not self.targetAllie or
            targetLeek.isEnemy and shooterLeek.isEnemy and not self.targetAllie or
            targetLeek.isEnemy and shooterLeek.isAllie and not self.targetEnemy or
            targetLeek.isAllie and shooterLeek.isEnemy and not self.targetEnemy or
            targetLeek.isSummon and not self.targetSummon or
            not targetLeek.isSummon and not self.targetNonSummon or
            self.modNoRep and self.effectType in target.appliedEffectByCategories[self.category] or
            shooter.entity == target.entity and not self.targetCaster):
            return
        
        if self.modMulti:
            AoE *= nbTargets
        
        getattr(self, self.simulateUseFunction)(shooter,target)

    ##
    # __str__
    ##
    def __str__(self) -> str:
        """Les objets de engine renvoi aux moins leur nom et leur id."""  # ruff: ignore[missing-docstring-returns-section]
        return f"{self.TYPE_TRANSLATOR[self.effectType][0]}: {self.category} min:{self.minEffect} max:{self.maxEffect} mid:{self.midEffect}"  # ruff: ignore[line-too-long]
