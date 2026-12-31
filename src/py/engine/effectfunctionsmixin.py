# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsule le calcul des effets."""

from __future__ import annotations

from abc import ABC, abstractmethod
from enum import StrEnum
from typing import TYPE_CHECKING, Final, Self

if TYPE_CHECKING:
    from .round.roundleek import RoundLeek
    from .boardleek import BoardLeek


########################################################################################
# EffectFunctionsMixin
########################################################################################
class EffectFunctionsMixin(ABC):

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

    TYPE_TRANSLATOR: Final[tuple[tuple[str, Category, str], ...]] = (
        ("Effect.UNKNOWN",Category.OTHER,"effectDefault"),
        ("Effect.DAMAGE",Category.DAMAGE,"effectDamage"),
        ("Effect.HEAL",Category.HEAL,"effectHeal"),
        ("Effect.BUFF_STRENGTH",Category.BUFF,"effectBuffStrength"),
        ("Effect.RAW_BUFF_AGILITY",Category.BUFF,"effectRawBuffAgility"),
        ("Effect.RELATIVE_SHIELD",Category.PROTECTION,"effectRelativeShield"),
        ("Effect.ABSOLUTE_SHIELD",Category.PROTECTION,"effectAbsoluteShield"),
        ("Effect.BUFF_MP",Category.MP_BUFF,"effectBuffMP"),
        ("Effect.BUFF_TP",Category.BUFF,"effectBuffTP"),
        ("Effect.DEBUFF",Category.OTHER,"effectDefault"),  # TODO: Effect.DEBUFF
        ("Effect.TELEPORT",Category.MOVE,"effectDefault"),
        ("Effect.INVERT",Category.MOVE,"effectDefault"),
        ("Effect.BOOST_MAX_LIFE",Category.BUFF,"effectBoostMaxLife"),
        ("Effect.POISON",Category.DAMAGE,"effectPoison"),
        ("Effect.SUMMON",Category.BULB,"effectDefault"),
        ("Effect.RESURRECT",Category.OTHER,"effectDefault"),
        ("Effect.KILL",Category.DAMAGE,"effectKill"),
        ("Effect.SHACKLE_MP",Category.DEBUFF,"effectShackleMP"),
        ("Effect.SHACKLE_TP",Category.DEBUFF,"effectShackleTP"),
        ("Effect.SHACKLE_STRENGTH",Category.DEBUFF,"effectShackleStrength"),
        ("Effect.DAMAGE_RETURN",Category.BUFF,"effectDamageReturn"),
        ("Effect.BUFF_RESISTANCE",Category.BUFF,"effectBuffResistance"),
        ("Effect.BUFF_WISDOM",Category.BUFF,"effectBuffWisdom"),
        ("Effect.ANTIDOTE",Category.OTHER,"effectDefault"),
        ("Effect.SHACKLE_MAGIC",Category.DEBUFF,"effectShackleMagic"),
        ("Effect.AFTEREFFECT",Category.DAMAGE,"effectAfterEffect"),
        ("Effect.VULNERABILITY",Category.DEBUFF,"effectVulnerability"),
        ("Effect.ABSOLUTE_VULNERABILITY",Category.DEBUFF,"effectAbsoluteVulnerability"),
        ("Effect.LIFE_DAMAGE",Category.DAMAGE,"effectLifeDamage"),
        ("Effect.STEAL_ABSOLUTE_SHIELD",Category.OTHER,"effectDefault"),  # TODO: effect
        ("Effect.NOVA_DAMAGE",Category.BUFF,"effectNovaDamage"),
        ("Effect.RAW_BUFF_MP",Category.MP_BUFF,"effectRawBuffMP"),
        ("Effect.RAW_BUFF_TP",Category.BUFF,"effectRawBuffTP"),
        ("Effect.POISON_TO_SCIENCE",Category.OTHER,"effectDefault"),
        ("Effect.DAMAGE_TO_ABSOLUTE_SHIELD",Category.OTHER,"effectDefault"),
        ("Effect.DAMAGE_TO_STRENGTH",Category.OTHER,"effectDefault"),
        ("Effect.NOVA_DAMAGE_TO_MAGIC",Category.OTHER,"effectDefault"),
        ("Effect.RAW_ABSOLUTE_SHIELD",Category.PROTECTION,"effectRawAbsoluteShield"),
        ("Effect.RAW_BUFF_STRENGTH",Category.BUFF,"effectRawBuffStrength"),
        ("Effect.RAW_BUFF_MAGIC",Category.BUFF,"effectRawBuffMagic"),
        ("Effect.RAW_BUFF_SCIENCE",Category.BUFF,"effectRawBuffScience"),
        ("Effect.BUFF_AGILITY",Category.BUFF,"effectBuffAgility"),
        ("Effect.RAW_BUFF_RESISTANCE",Category.BUFF,"effectRawBuffResistance"),
        ("Effect.PROPAGATION",Category.OTHER,"effectDefault"),
        ("Effect.RAW_BUFF_WISDOM",Category.BUFF,"effectRawBuffWisdom"),
        ("Effect.NOVA_VITALITY",Category.BUFF,"effectNovaVitality"),
        ("Effect.ATTRACT",Category.MOVE,"effectDefault"),
        ("Effect.SHACKLE_AGILITY",Category.DEBUFF,"effectShackleAgility"),
        ("Effect.SHACKLE_WISDOM",Category.DEBUFF,"effectShackleWisdom"),
        ("Effect.REMOVE_SHACKLES",Category.OTHER,"effectDefault"),
        ("Effect.MOVED_TO_MP",Category.OTHER,"effectDefault"),
        ("Effect.PUSH",Category.MOVE,"effectDefault"),
        ("Effect.RAW_BUFF_POWER",Category.BUFF,"effectRawBuffPower"),
        ("Effect.REPEL",Category.OTHER,"effectDefault"),
        ("Effect.RAW_RELATIVE_SHIELD",Category.PROTECTION,"effectRawRelativeShield"),
        ("Effect.ALLY_KILLED_TO_AGILITY",Category.OTHER,"effectDefault"),
        ("Effect.KILL_TO_TP",Category.OTHER,"effectDefault"),
        ("Effect.RAW_HEAL",Category.HEAL,"effectRawHeal"),
        ("Effect.CRITICAL_TO_HEAL",Category.OTHER,"effectDefault"),
        ("Effect.ADD_STATE",Category.OTHER,"effectDefault"),
        ("Effect.EXASPERATION", Category.OTHER,"effectDefault"),
        ("Effect.STEAL_LIFE", Category.OTHER, "EffectDefault"),
        ("Effect.MULTIPLY_STATS",Category.OTHER,"effectDefault"),
        ("Effect.DAMAGE_TO_RESISTANCE",Category.OTHER,"effectDefault"),  # passif
        ("Effect.SUPERINFECTION",Category.OTHER,"effectDefault"),
        ("Effect.RAW_SHACKLE_STRENGTH",Category.OTHER,"effectDefault")
    )

    effectType:int

    ##
    # checkData
    ##
    @classmethod
    def checkData(cls: type[Self]) -> None:
        """Verifie si tous les effets du jeu sont bien coder dans le moteur."""
        effectList:list[int] = Effect.getAll()
        for effectType in effectList:
            if effectType >= len(cls.TYPE_TRANSLATOR):
                Debug.log(f"EffectFunctionsMixin.checkData: type ({effectType}) inconnu",
                          Color.RED)
                Registers.set(f"type ({effectType}) inconnu",
                              "EffectFunctionsMixin.checkData")
            else:
                Debug.log(cls.TYPE_TRANSLATOR[effectType][0])

    ##
    # targetDmg
    ##
    def targetDmg(self):
        pass
    
    #############################################################################################
    # Effect functions
    #############################################################################################
    
    ##
    # effectDefault
    ##
    def effectDefault(self, shooter:RoundLeek, target:RoundLeek):
        """Leve une erreur et ne fait rien. L'effet n'est pas codé."""
        strType:str = self.TYPE_TRANSLATOR[self.effectType][0]
        Debug.log(f"EffectFunctionsMixin.effectDefault: type({strType}) non géré", Color.RED)
        Registers.set(f"type({strType}) non géré", "EffectFunctionsMixin.effectDefault")

    ##
    # effectDamage
    ##
    def effectDamage(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectHeal
    ##
    def effectHeal(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffStrength
    ##
    def effectBuffStrength(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffAgility
    ##
    def effectRawBuffAgility(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRelativeShield
    ##
    def effectRelativeShield(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAbsoluteShield
    ##
    def effectAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffMP
    ##
    def effectBuffMP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffTP
    ##
    def effectBuffTP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBoostMaxLife
    ##
    def effectBoostMaxLife(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectPoison
    ##
    def effectPoison(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectKill
    ##
    def effectKill(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleMP
    ##
    def effectShackleMP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleTP
    ##
    def effectShackleTP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleStrength
    ##
    def effectShackleStrength(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectDamageReturn
    ##
    def effectDamageReturn(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffResistance
    ##
    def effectBuffResistance(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffWisdom
    ##
    def effectBuffWisdom(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleMagic
    ##
    def effectShackleMagic(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAftereffect
    ##
    def effectAftereffect(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectVulnerability
    ##
    def effectVulnerability(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAbsoluteVulnerability
    ##
    def effectAbsoluteVulnerability(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectLifeDamage
    ##
    def effectLifeDamage(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectNovaDamage
    ##
    def effectNovaDamage(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffMP
    ##
    def effectRawBuffMP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffTP
    ##
    def effectRawBuffTP(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawAbsoluteShield
    ##
    def effectRawAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffStrength
    ##
    def effectRawBuffStrength(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffMagic
    ##
    def effectRawBuffMagic(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffScience
    ##
    def effectRawBuffScience(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffAgility
    ##
    def effectBuffAgility(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffResistance
    ##
    def effectRawBuffResistance(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffWisdom
    ##
    def effectRawBuffWisdom(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectNovaVitality
    ##
    def effectNovaVitality(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleAgility
    ##
    def effectShackleAgility(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleWisdom
    ##
    def effectShackleWisdom(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffPower
    ##
    def effectRawBuffPower(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawRelativeShield
    ##
    def effectRawRelativeShield(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawHeal
    ##
    def effectRawHeal(self, shooter:RoundLeek, target:RoundLeek):
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        
