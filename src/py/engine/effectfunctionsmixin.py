# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

"""Encapsule le calcul des effets."""

from __future__ import annotations

from abc import ABC
from enum import StrEnum
from typing import TYPE_CHECKING, Final, Self

from .functions import dictpush

if TYPE_CHECKING:
    from .roundleek import RoundLeek
    from .tool import Tool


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
    owner:Tool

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

    ####################################################################################
    # Macro functions
    ####################################################################################

    ##
    # _targetDmg
    # penser a modifier _targetDmgRound si on modifie ici
    ##
    def _targetDmg(self, mini:int, maxi:int, mid:int) -> tuple[float,float,float]:
        return (max(0.0, self.tmpMinEffect * (1.0 + (mini / 100.0))),
                max(0.0, self.tmpMaxEffect * (1.0 + (maxi / 100.0))),
                max(0.0, self.tmpMidEffect * (1.0 + (mid / 100.0))))

    ##
    # _targetDmgRound
    # penser a modifier _targetDmg si on modifie ici
    ##
    def _targetDmgRound(self, mini:int, maxi:int, mid:int) -> tuple[int,int,int]:
        return (max(0, round(self.tmpMinEffect * (1.0 + (mini / 100.0)))),
                max(0, round(self.tmpMaxEffect * (1.0 + (maxi / 100.0)))),
                max(0, round(self.tmpMidEffect * (1.0 + (mid / 100.0)))))

    ##
    # _applyDmg
    ##
    @staticmethod
    def _applyDmg(target:RoundLeek, mini:int, maxi:int, mid:int) -> None:
        target.minInjury += mini
        target.maxInjury += maxi
        target.midInjury += mid
        target.minLife -= maxi
        target.maxLife -= mini
        target.midLife -= mid

    ##
    # _applyErosion
    ##
    def _applyErosion(self, target:RoundLeek, erosionFactor:float,
                      mini:int, maxi:int) -> None:
        target.maxTotalLife = max(target.maxLife, target.maxTotalLife -
                                  round(erosionFactor * mini))
        target.minTotalLife = max(target.minLife, target.minTotalLife -
                                  round((erosionFactor + Fight.Erosion.CRITICAL_BONUS) *
                                         maxi))
        target.midTotalLife = max(target.midLife, target.midTotalLife -
                                  round((erosionFactor + Fight.Erosion.CRITICAL_BONUS) *
                                         self.tmpMidCriticalLuck))

    ##
    # _applyHeal
    ##
    @staticmethod
    def _applyHeal(target:RoundLeek, rmini:int, rmaxi:int, rmid:int) -> None:
        tmpMini:int = min(rmini, target.minTotalLife - target.minLife)
        tmpMaxi:int = min(rmaxi, target.maxTotalLife - target.maxLife)
        tmpMid:int = min(rmid, target.midTotalLife - target.midLife)
        target.minInjury -= tmpMaxi  # injury target
        target.maxInjury -= tmpMini
        target.midInjury -= tmpMid
        target.minLife += tmpMini  # life target
        target.maxLife += tmpMaxi
        target.midLife += tmpMid

    ##
    # _dmgReturn
    ##
    @staticmethod
    def _dmgReturn(target:RoundLeek, mini:float, maxi:float,
                   mid:float) -> tuple[int,int,int]:
        return (round(mini * target.minDmgReturn / 100.0),
                round(maxi * target.maxDmgReturn / 100.0),
                round(mid * target.midDmgReturn / 100.0))

    ##
    # _shield
    ##
    @staticmethod
    def _shield(target:RoundLeek, mini:float, maxi:float,
                mid:float) -> tuple[int,int,int]:
        return (max(0,round(mini * (1 - (target.maxRelativeShield / 100)) -
                            target.maxAbsoluteShield)),
                max(0,round(maxi * (1 - (target.minRelativeShield / 100)) -
                            target.minAbsoluteShield)),
                max(0,round(mid * (1 - (target.midRelativeShield / 100)) -
                            target.midAbsoluteShield)))

    ##
    # _lifeSteal
    ##
    @staticmethod
    def _lifeSteal(shooter:RoundLeek, rmin:int, rmax:int,rmid:int, drmin:int, drmax:int,
                   drmid:int) -> tuple[int,int,int]:
        return (max(drmin - round(rmax * (shooter.maxWisdom / 1000)),
                    shooter.minLife - shooter.minTotalLife),
                max(drmax - round(rmin * (shooter.minWisdom / 1000)),
                    shooter.maxLife - shooter.maxTotalLife),
                max(drmid - round(rmid * (shooter.midWisdom / 1000)),
                    shooter.midLife - shooter.midTotalLife))

    ####################################################################################
    # Effect functions
    ####################################################################################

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
        (rmini, rmaxi, rmid) = self._shield(target,mini,maxi,mid)
        self._applyDmg(target, rmini, rmaxi, rmid)
        self._applyErosion(target, Fight.Erosion.DAMAGE, rmini, rmaxi)
        if target.entity != shooter.entity:
            (drMin, drMax, drMid) = self._dmgReturn(target, mini, maxi, mid)
            (sMin, sMax, sMid) = self._lifeSteal(shooter,rmini,rmaxi,rmid,drMin,drMax,drMid)
            self._applyDmg(shooter, sMin, sMax, sMid)
            self._applyErosion(shooter, Fight.Erosion.DAMAGE, drMin, drMax)

    ##
    # _effectHeal
    ##
    def _effectHeal(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minWisdom, shooter.maxWisdom, shooter.midWisdom)
        self._applyHeal(target, mini, maxi, mid)

    ##
    # _effectBuffStrength
    ##
    def _effectBuffStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minStrength += mini
        target.maxStrength += maxi
        target.midStrength += mid

    ##
    # effectRawBuffAgility
    ##
    def _effectRawBuffAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minAgility += round(self.tmpMinEffect)
        target.maxAgility += round(self.tmpMaxEffect)
        target.midAgility += round(self.tmpMidEffect)

    ##
    # effectRelativeShield
    ##
    def _effectRelativeShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minResistance, shooter.maxResistance, shooter.midResistance)
        target.maxRelativeShield += mini
        target.minRelativeShield += maxi
        target.midRelativeShield += mid

    ##
    # effectAbsoluteShield
    ##
    def effectAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minResistance, shooter.maxResistance, shooter.midResistance);
        target.minAbsoluteShield += mini
        target.maxAbsoluteShield += maxi
        target.midAbsoluteShield += mid

    ##
    # effectBuffMP
    ##
    def _effectBuffMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minMP += mini
        target.maxMP += maxi
        target.midMP += mid

    ##
    # effectBuffTP
    ##
    def effectBuffTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minTP += mini
        target.maxTP += maxi
        target.midTP += mid

    ##
    # effectBoostMaxLife
    ##
    def _effectBoostMaxLife(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (rmini, rmaxi, rmid) = self._targetDmgRound(shooter.minWisdom, shooter.maxWisdom, shooter.midWisdom)
        target.maxTotalLife += rmaxi
        target.minTotalLife += rmini
        target.midTotalLife += rmid
        self._applyHeal(target, rmini, rmaxi, rmid)
        

    ##
    # effectPoison
    ##
    def effectPoison(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        self._applyDmg(target, mini, maxi, mid)
        self._applyErosion(target,Fight.Erosion.POISON, mini, maxi)
        category:str = self.TYPE_TRANSLATOR[self.effectType][1]
        appliedEffect:list[bool|int] = [self.effectType,mid,shooter.entity.id, Fight.turn, False, self.owner.item.id,0]
        dictpush(target.appliedEffectByCategories[category], self.effectType, appliedEffect)
        # TODO: comment calculer les coups suivants ?

    ##
    # effectKill
    ##
    def _effectKill(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        self._applyDmg(target, target.minLife, target.maxLife, target.midLife) 

    ##
    # effectShackleMP
    ##
    def _effectShackleMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        target.minMP -= mini
        target.maxMP -= maxi
        target.midMP -= mid

    ##
    # effectShackleTP
    ##
    def _effectShackleTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        mini = self._targetDmgRound(shooter.minMagic, shooter.maxMagic,
                                    shooter.midMagic)[0]
        target.minTP -= mini
        target.maxTP -= mini
        target.midTP -= mini

    ##
    # effectShackleStrength
    ##
    def _effectShackleStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        target.minStrength -= mini
        target.maxStrength -= maxi
        target.midStrength -= mid

    ##
    # effectDamageReturn
    ##
    def _effectDamageReturn(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minAgility, shooter.maxAgility, shooter.midAgility)
        target.minDmgReturn += mini
        target.maxDmgReturn += maxi
        target.midDmgReturn += mid

    ##
    # effectBuffResistance
    ##
    def _effectBuffResistance(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minResistance += mini
        target.maxResistance += maxi
        target.midResistance += mid

    ##
    # effectBuffWisdom
    ##
    def _effectBuffWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini,  maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minWisdom += mini
        target.maxWisdom += maxi
        target.midWisdom += mid

    ##
    # effectShackleMagic
    ##
    def _effectShackleMagic(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        target.minMagic -= mini
        target.maxMagic -= maxi
        target.midAgility -= mid

    ##
    # effectAftereffect
    ##
    def _effectAfterEffect(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (rmini, rmaxi, rmid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience);
        self._applyDmg(target,rmini, rmaxi, rmid)
        self._applyErosion(target, Fight.Erosion.DAMAGE, rmini, rmaxi)
        

    ##
    # effectVulnerability
    ##
    def _effectVulnerability(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minRelativeShield -= round(self.tmpMinEffect)
        target.maxRelativeShield -= round(self.tmpMaxEffect)
        target.midRelativeShield -= round(self.tmpMidEffect)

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
        mini = max(0.0, self.tmpMinEffect/100*shooter.minLife)
        maxi = max(0.0, self.tmpMaxEffect/100*shooter.maxLife)
        mid = max(0.0, self.tmpMidEffect/100*shooter.midLife)
        (rmini, rmaxi, rmid) = self._shield(target,mini,maxi,mid)
        self._applyDmg(target, rmini, rmaxi, rmid)
        self._applyErosion(target, Fight.Erosion.DAMAGE, rmini, rmaxi)
        if target.entity != shooter.entity:
            (drMin, drMax, drMid) = self._dmgReturn(target, mini, maxi, mid)
            self._applyDmg(shooter, drMin, drMax, drMid)
            self._applyErosion(shooter, Fight.Erosion.DAMAGE, drMin, drMax)

    ##
    # effectNovaDamage
    ##
    def _effectNovaDamage(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        self._applyErosion(shooter, Fight.Erosion.DAMAGE, mini, maxi)

    ##
    # effectRawBuffMP
    ##
    def _effectRawBuffMP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minMP += round(self.tmpMinEffect)
        target.maxMP += round(self.tmpMaxEffect)
        target.midMP += round(self.tmpMidEffect)

    ##
    # effectRawBuffTP
    ##
    def _effectRawBuffTP(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minTP += round(self.tmpMinEffect)
        target.maxTP += round(self.tmpMaxEffect)
        target.midTP += round(self.tmpMidEffect)

    ##
    # effectRawAbsoluteShield
    ##
    def _effectRawAbsoluteShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minAbsoluteShield += round(self.tmpMinEffect)
        target.maxAbsoluteShield += round(self.tmpMaxEffect)
        target.midAbsoluteShield += round(self.tmpMidEffect)

    ##
    # effectRawBuffStrength
    ##
    def _effectRawBuffStrength(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minStrength += round(self.tmpMinEffect)
        target.maxStrength += round(self.tmpMaxEffect)
        target.midStrength += round(self.tmpMidEffect)

    ##
    # effectRawBuffMagic
    ##
    def _effectRawBuffMagic(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minMagic += round(self.tmpMinEffect)
        target.maxMagic += round(self.tmpMaxEffect)
        target.midMagic += round(self.tmpMidEffect)

    ##
    # effectRawBuffScience
    ##
    def _effectRawBuffScience(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minScience += round(self.tmpMinEffect)
        target.maxScience += round(self.tmpMaxEffect)
        target.midScience += round(self.tmpMidEffect)

    ##
    # effectBuffAgility
    ##
    def _effectBuffAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.minAgility += mini
        target.maxAgility += maxi
        target.midAgility += mid

    ##
    # effectRawBuffResistance
    ##
    def _effectRawBuffResistance(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minResistance += round(self.tmpMinEffect)
        target.maxResistance += round(self.tmpMaxEffect)
        target.midResistance += round(self.tmpMidEffect)

    ##
    # effectRawBuffWisdom
    ##
    def _effectRawBuffWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minWisdom += round(self.tmpMinEffect)
        target.maxWisdom += round(self.tmpMaxEffect)
        target.midWisdom += round(self.tmpMidEffect)

    ##
    # effectNovaVitality
    ##
    def _effectNovaVitality(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minScience, shooter.maxScience, shooter.midScience)
        target.maxTotalLife += mini
        target.minTotalLife += maxi
        target.midTotalLife += mid

    ##
    # effectShackleAgility
    ##
    def _effectShackleAgility(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        target.minAgility -= mini
        target.maxAgility -= maxi
        target.midAgility -= mid

    ##
    # effectShackleWisdom
    ##
    def _effectShackleWisdom(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        (mini, maxi, mid) = self._targetDmgRound(shooter.minMagic, shooter.maxMagic, shooter.midMagic)
        target.minWisdom -= mini
        target.maxWisdom -= maxi
        target.midWisdom -= mid

    ##
    # effectRawBuffPower
    ##
    def _effectRawBuffPower(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minPower += round(self.tmpMinEffect)
        target.maxPower += round(self.tmpMaxEffect)
        target.midPower += round(self.tmpMidEffect)

    ##
    # effectRawRelativeShield
    ##
    def _effectRawRelativeShield(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        target.minRelativeShield += round(self.tmpMinEffect)
        target.maxRelativeShield += round(self.tmpMaxEffect)
        target.midRelativeShield += round(self.tmpMidEffect)

    ##
    # effectRawHeal
    ##
    def _effectRawHeal(self, shooter:RoundLeek, target:RoundLeek) -> None:
        """Calcul les caracteristiques du shooter et de la target pour cet effet."""
        self._applyHeal(target, round(self.tmpMinEffect), round(self.tmpMaxEffect), round(self.tmpMidEffect))
