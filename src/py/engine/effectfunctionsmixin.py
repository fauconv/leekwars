# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsule le calcul des effets."""

from __future__ import annotations

from abc import ABC
from enum import StrEnum
from typing import TYPE_CHECKING, Final, Self

if TYPE_CHECKING:
    from .roundleek import RoundLeek


########################################################################################
# EffectFunctionsMixin
########################################################################################
class EffectFunctionsMixin(ABC):
    """Mixin pour BoardEffect."""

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
        ("Effect.UNKNOWN",Category.OTHER,"_effectDefault"),
        ("Effect.DAMAGE",Category.DAMAGE,"_effectDamage"),
        ("Effect.HEAL",Category.HEAL,"_effectHeal"),
        ("Effect.BUFF_STRENGTH",Category.BUFF,"_effectBuffStrength"),
        ("Effect.RAW_BUFF_AGILITY",Category.BUFF,"_effectRawBuffAgility"),
        ("Effect.RELATIVE_SHIELD",Category.PROTECTION,"_effectRelativeShield"),
        ("Effect.ABSOLUTE_SHIELD",Category.PROTECTION,"_effectAbsoluteShield"),
        ("Effect.BUFF_MP",Category.MP_BUFF,"_effectBuffMP"),
        ("Effect.BUFF_TP",Category.BUFF,"_effectBuffTP"),
        ("Effect.DEBUFF",Category.OTHER,"_effectDefault"),  # TODO: Effect.DEBUFF
        ("Effect.TELEPORT",Category.MOVE,"_effectDefault"),
        ("Effect.INVERT",Category.MOVE,"_effectDefault"),
        ("Effect.BOOST_MAX_LIFE",Category.BUFF,"_effectBoostMaxLife"),
        ("Effect.POISON",Category.DAMAGE,"_effectPoison"),
        ("Effect.SUMMON",Category.BULB,"_effectDefault"),
        ("Effect.RESURRECT",Category.OTHER,"_effectDefault"),
        ("Effect.KILL",Category.DAMAGE,"_effectKill"),
        ("Effect.SHACKLE_MP",Category.DEBUFF,"_effectShackleMP"),
        ("Effect.SHACKLE_TP",Category.DEBUFF,"_effectShackleTP"),
        ("Effect.SHACKLE_STRENGTH",Category.DEBUFF,"_effectShackleStrength"),
        ("Effect.DAMAGE_RETURN",Category.BUFF,"_effectDamageReturn"),
        ("Effect.BUFF_RESISTANCE",Category.BUFF,"_effectBuffResistance"),
        ("Effect.BUFF_WISDOM",Category.BUFF,"_effectBuffWisdom"),
        ("Effect.ANTIDOTE",Category.OTHER,"_effectDefault"),
        ("Effect.SHACKLE_MAGIC",Category.DEBUFF,"_effectShackleMagic"),
        ("Effect.AFTEREFFECT",Category.DAMAGE,"_effectAfterEffect"),
        ("Effect.VULNERABILITY",Category.DEBUFF,"_effectVulnerability"),
        ("Effect.ABSOLUTE_VULNERABILITY",Category.DEBUFF,"_effectAbsoluteVulnerability"),
        ("Effect.LIFE_DAMAGE",Category.DAMAGE,"_effectLifeDamage"),
        ("Effect.STEAL_ABSOLUTE_SHIELD",Category.OTHER,"_effectDefault"),  # TODO: effec
        ("Effect.NOVA_DAMAGE",Category.BUFF,"_effectNovaDamage"),
        ("Effect.RAW_BUFF_MP",Category.MP_BUFF,"_effectRawBuffMP"),
        ("Effect.RAW_BUFF_TP",Category.BUFF,"_effectRawBuffTP"),
        ("Effect.POISON_TO_SCIENCE",Category.OTHER,"_effectDefault"),
        ("Effect.DAMAGE_TO_ABSOLUTE_SHIELD",Category.OTHER,"_effectDefault"),
        ("Effect.DAMAGE_TO_STRENGTH",Category.OTHER,"_effectDefault"),
        ("Effect.NOVA_DAMAGE_TO_MAGIC",Category.OTHER,"_effectDefault"),
        ("Effect.RAW_ABSOLUTE_SHIELD",Category.PROTECTION,"_effectRawAbsoluteShield"),
        ("Effect.RAW_BUFF_STRENGTH",Category.BUFF,"_effectRawBuffStrength"),
        ("Effect.RAW_BUFF_MAGIC",Category.BUFF,"_effectRawBuffMagic"),
        ("Effect.RAW_BUFF_SCIENCE",Category.BUFF,"_effectRawBuffScience"),
        ("Effect.BUFF_AGILITY",Category.BUFF,"_effectBuffAgility"),
        ("Effect.RAW_BUFF_RESISTANCE",Category.BUFF,"_effectRawBuffResistance"),
        ("Effect.PROPAGATION",Category.OTHER,"_effectDefault"),
        ("Effect.RAW_BUFF_WISDOM",Category.BUFF,"_effectRawBuffWisdom"),
        ("Effect.NOVA_VITALITY",Category.BUFF,"_effectNovaVitality"),
        ("Effect.ATTRACT",Category.MOVE,"_effectDefault"),
        ("Effect.SHACKLE_AGILITY",Category.DEBUFF,"_effectShackleAgility"),
        ("Effect.SHACKLE_WISDOM",Category.DEBUFF,"_effectShackleWisdom"),
        ("Effect.REMOVE_SHACKLES",Category.OTHER,"_effectDefault"),
        ("Effect.MOVED_TO_MP",Category.OTHER,"_effectDefault"),
        ("Effect.PUSH",Category.MOVE,"_effectDefault"),
        ("Effect.RAW_BUFF_POWER",Category.BUFF,"_effectRawBuffPower"),
        ("Effect.REPEL",Category.OTHER,"_effectDefault"),
        ("Effect.RAW_RELATIVE_SHIELD",Category.PROTECTION,"_effectRawRelativeShield"),
        ("Effect.ALLY_KILLED_TO_AGILITY",Category.OTHER,"_effectDefault"),
        ("Effect.KILL_TO_TP",Category.OTHER,"_effectDefault"),
        ("Effect.RAW_HEAL",Category.HEAL,"_effectRawHeal"),
        ("Effect.CRITICAL_TO_HEAL",Category.OTHER,"_effectDefault"),
        ("Effect.ADD_STATE",Category.OTHER,"_effectDefault"),
        ("Effect.EXASPERATION", Category.OTHER,"_effectDefault"),
        ("Effect.STEAL_LIFE", Category.OTHER, "_effectDefault"),
        ("Effect.MULTIPLY_STATS",Category.OTHER,"_effectDefault"),
        ("Effect.DAMAGE_TO_RESISTANCE",Category.OTHER,"_effectDefault"),  # passif
        ("Effect.SUPERINFECTION",Category.OTHER,"_effectDefault"),
        ("Effect.RAW_SHACKLE_STRENGTH",Category.OTHER,"_effectDefault")
    )

    effectType:int

    tmpMidCriticalLuck:float
    tmpMinEffect:float
    tmpMaxEffect:float
    tmpMidEffect:float

    ##
    # checkData
    ##
    @classmethod
    def checkData(cls: type[Self]) -> None:
        """Verifie si tous les effets du jeu sont bien coder dans le moteur."""
        effectList:list[int] = Effect.getAll()
        for effectType in effectList:
            if effectType >= len(cls.TYPE_TRANSLATOR):
                Debug.log(f"EffectFunctionsMixin.checkData: type {effectType} inconnu",
                          Color.RED)
                Registers.set(f"type ({effectType}) inconnu",
                              "EffectFunctionsMixin.checkData")
            else:
                Debug.log(cls.TYPE_TRANSLATOR[effectType][0])

    #############################################################################################
    # Macro functions
    #############################################################################################

    ##
    # _targetDmg
    ##
    def _targetDmg(self, mini:int, maxi:int, mid:int) -> tuple[float,float,float]:
        return (max(0.0, self.tmpMinEffect*(1.0+(mini/100.0))),
                max(0.0, self.tmpMaxEffect*(1.0+(maxi/100.0))),
                max(0.0, self.tmpMidEffect*(1.0+(mid/100.0))))
    
    ##
    # _applyDmg
    ##
    def _applyDmg(self, target:RoundLeek, mini:int, maxi:int, mid:int) -> None:
        target.minInjury += mini
        target.maxInjury += maxi
        target.midInjury += mid
        target.minLife -= maxi
        target.maxLife -= mini
        target.midLife -= mid
    
    ##
    # _applyErosion
    ##
    def _applyErosion(self, target:RoundLeek, erosionFactor:float, mini:int, maxi:int, mid:int) -> None:
        target.maxTotalLife = max(target.maxLife, target.maxTotalLife-round(erosionFactor * mini))
        target.minTotalLife = max(target.minLife, target.minTotalLife-round((erosionFactor + Fight.Erosion.CRITICAL_BONUS) * maxi))
        target.midTotalLife = max(target.midLife, target.midTotalLife-round((erosionFactor + Fight.Erosion.CRITICAL_BONUS) * mid))
    
    ##
    # _applyHeal
    ##
    def _applyHeal(self, target:RoundLeek, rmini:int, rmaxi:int, rmid:int):
        tmpMini:int = min(rmini, target.minTotalLife-target.minLife)
        tmpMaxi:int = min(rmaxi, target.maxTotalLife-target.maxLife)
        tmpMid:int = min(rmid, target.midTotalLife-target.midLife)
        target.minInjury -= tmpMaxi  # injury target
        target.maxInjury -= tmpMini
        target.midInjury -= tmpMid
        target.minLife += tmpMini  # life target
        target.maxLife += tmpMaxi
        target.midLife += tmpMid

    ##
    # _dmgReturn
    ##
    def _dmgReturn(self, target:RoundLeek, mini:float, maxi:float, mid:float) -> tuple[int,int,int]:
        return (round(mini * target.minDmgReturn / 100.0),
                round(maxi * target.maxDmgReturn / 100.0),
                round(mid * target.midDmgReturn / 100.0))

    #############################################################################################
    # Effect functions
    #############################################################################################

    ##
    # _effectDefault
    ##
    def _effectDefault(self, shooter:RoundLeek, target:RoundLeek) -> None:  # ruff: ignore[unused-method-parameter]
        """Leve une erreur et ne fait rien. L'effet n'est pas codé."""
        strType:str = self.TYPE_TRANSLATOR[self.effectType][0]
        Debug.log(f"EffectFunctionsMixin.effectDefault: type({strType}) non géré",
                  Color.RED)
        Registers.set(f"type({strType}) non géré", "EffectFunctionsMixin.effectDefault")

    ##
    # _effectDamage
    ##
    def _effectDamage(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmg(shooter.minStrength, shooter.maxStrength, shooter.midStrength)
        dmgReturn:tuple[int,int,int] = (0,0,0)
        if target.entity != shooter.entity:
            dmgReturn = self._dmgReturn(target, mini, maxi, mid)
        

    ##
    # _effectHeal
    ##
    def _effectHeal(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # _effectBuffStrength
    ##
    def _effectBuffStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minStrength += round(mini)
        target.maxStrength += round(maxi)
        target.midStrength += round(mid)

    ##
    # effectRawBuffAgility
    ##
    def _effectRawBuffAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRelativeShield
    ##
    def _effectRelativeShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAbsoluteShield
    ##
    def effectAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minResistance, shooter.maxResistance, shooter.midResistance);
        target.minAbsoluteShield += round(mini)
        target.maxAbsoluteShield += round(maxi)
        target.midAbsoluteShield += round(mid)

    ##
    # effectBuffMP
    ##
    def _effectBuffMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minMP += round(mini)
        target.maxMP += round(maxi)
        target.midMP += round(mid)

    ##
    # effectBuffTP
    ##
    def effectBuffTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minTP += round(mini)
        target.maxTP += round(maxi)
        target.midTP += round(mid)

    ##
    # effectBoostMaxLife
    ##
    def _effectBoostMaxLife(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minWisdom, shooter.maxWisdom, shooter.midWisdom)
        rmini:int = round(mini)
        rmaxi:int = round(maxi)
        rmid:int = round(mid)
        target.maxTotalLife += rmaxi
        target.minTotalLife += rmini
        target.midTotalLife += rmid
        self._applyHeal(target, rmini, rmaxi, rmid)
        

    ##
    # effectPoison
    ##
    def effectPoison(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectKill
    ##
    def _effectKill(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleMP
    ##
    def _effectShackleMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleTP
    ##
    def _effectShackleTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleStrength
    ##
    def _effectShackleStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectDamageReturn
    ##
    def _effectDamageReturn(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffResistance
    ##
    def _effectBuffResistance(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minResistance += round(mini)
        target.maxResistance += round(maxi)
        target.midResistance += round(mid)

    ##
    # effectBuffWisdom
    ##
    def _effectBuffWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minWisdom += round(mini)
        target.maxWisdom += round(maxi)
        target.midWisdom += round(mid)

    ##
    # effectShackleMagic
    ##
    def _effectShackleMagic(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAftereffect
    ##
    def _effectAfterEffect(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience);
        rmini:int = round(mini)
        rmaxi:int = round(maxi)
        rmid:int = round(mid)
        self._applyDmg(target,rmini, rmaxi, rmid)
        self._applyErosion(target, Fight.Erosion.DAMAGE, rmini, rmaxi, rmid)
        

    ##
    # effectVulnerability
    ##
    def _effectVulnerability(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectAbsoluteVulnerability
    ##
    def _effectAbsoluteVulnerability(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minAbsoluteShield -= round(self.tmpMinEffect)
        target.maxAbsoluteShield -= round(self.tmpMaxEffect)
        target.midAbsoluteShield -= round(self.tmpMidEffect)
        

    ##
    # effectLifeDamage
    ##
    def _effectLifeDamage(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectNovaDamage
    ##
    def _effectNovaDamage(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffMP
    ##
    def _effectRawBuffMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        print ("non c est LA")

    ##
    # effectRawBuffTP
    ##
    def _effectRawBuffTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawAbsoluteShield
    ##
    def _effectRawAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffStrength
    ##
    def _effectRawBuffStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffMagic
    ##
    def _effectRawBuffMagic(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffScience
    ##
    def _effectRawBuffScience(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectBuffAgility
    ##
    def _effectBuffAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmg(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minAgility += round(mini)
        target.maxAgility += round(maxi)
        target.midAgility += round(mid)

    ##
    # effectRawBuffResistance
    ##
    def _effectRawBuffResistance(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffWisdom
    ##
    def _effectRawBuffWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectNovaVitality
    ##
    def _effectNovaVitality(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleAgility
    ##
    def _effectShackleAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectShackleWisdom
    ##
    def _effectShackleWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawBuffPower
    ##
    def _effectRawBuffPower(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawRelativeShield
    ##
    def _effectRawRelativeShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        

    ##
    # effectRawHeal
    ##
    def _effectRawHeal(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        
