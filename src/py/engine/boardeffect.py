#############################################################################
# BoardEffect
#############################################################################
from typing import Final

class BoardEffect:
    """ encapsule Effect"""

    CATEGORY_DAMAGE:Final[str]       = "categoryDamage";
    CATEGORY_PROTECTION:Final[str]   = "categoryProtection";
    CATEGORY_HEAL:Final[str]         = "categoryHeal";
    CATEGORY_HEAL_DEFAULT:Final[str] = "categoryHealDefault";
    CATEGORY_MP_DEBUFF:Final[str]    = "categoryMPBuff";
    CATEGORY_BUFF:Final[str]         = "categoryBuff";
    CATEGORY_DEBUFF:Final[str]       = "categoryDeBuff";
    CATEGORY_DEBUFF_DEFAULT:Final[str] = "categoryDeBuffDefault";
    CATEGORY_BULB:Final[str]         = "categoryBulb";
    CATEGORY_OTHER:Final[str]        = "categoryOther";  
    CATEGORY_MOVE:Final[str]         = "categoryMove";

    CATEGORIES:Final[list[str]] = [
        CATEGORY_DAMAGE,      # un effet qui produit des domage physique calculer par le moteur
        CATEGORY_PROTECTION,
        CATEGORY_HEAL,
        CATEGORY_MP_DEBUFF,
        CATEGORY_BUFF,
        CATEGORY_DEBUFF,
        CATEGORY_BULB,
        CATEGORY_OTHER,  
        CATEGORY_MOVE,   
    ]

    __CATEGORY_TRANSLATOR:list[list[str]] = [
        ["Effect.unknown",CATEGORY_OTHER,"effectDefault"],
        ["Effect.damage",CATEGORY_DAMAGE,"EffectDamage"],
        ["Effect.heal",CATEGORY_HEAL,"EffectHeal"],
        ["Effect.buff_strength",CATEGORY_BUFF,"EffectBuffStrength"],
        ["Effect.raw_buff_agility",CATEGORY_BUFF,"EffectRawBuffAgility"],
        ["Effect.relative_shield",CATEGORY_PROTECTION,"EffectRelativeShield"],
        ["Effect.absolute_shield",CATEGORY_PROTECTION,"EffectAbsoluteShield"],
        ["Effect.buff_mp",CATEGORY_MP_DEBUFF,"EffectBuffMP"],
        ["Effect.buff_tp",CATEGORY_BUFF,"EffectBuffTP"],
        ["Effect.debuff",CATEGORY_OTHER,"EffectDefault"], # TODO: Effect.DEBUFF
        ["Effect.teleport",CATEGORY_MOVE,"EffectDefault"],
        ["Effect.invert",CATEGORY_MOVE,"EffectDefault"],
        ["Effect.boost_max_life",CATEGORY_BUFF,"EffectBoostMaxLife"],
        ["Effect.poison",CATEGORY_DAMAGE,"EffectPoison"],
        ["Effect.summon",CATEGORY_BULB,"EffectDefault"],
        ["Effect.resurrect",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.kill",CATEGORY_DAMAGE,"EffectKill"],
        ["Effect.shackle_mp",CATEGORY_DEBUFF,"EffectShackleMP"],
        ["Effect.shackle_tp",CATEGORY_DEBUFF,"EffectShackleTP"],
        ["Effect.shackle_strength",CATEGORY_DEBUFF,"EffectShackleStrength"],
        ["Effect.damage_return",CATEGORY_BUFF,"EffectDamageReturn"],
        ["Effect.buff_resistance",CATEGORY_BUFF,"EffectBuffResistance"],
        ["Effect.buff_wisdom",CATEGORY_BUFF,"EffectBuffWisdom"],
        ["Effect.antidote",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.shackle_magic",CATEGORY_DEBUFF,"EffectShackleMagic"],
        ["Effect.aftereffect",CATEGORY_DAMAGE,"EffectAfterEffect"],
        ["Effect.vulnerability",CATEGORY_DEBUFF,"EffectVulnerability"],
        ["Effect.absolute_vulnerability",CATEGORY_DEBUFF,"EffectAbsoluteVulnerability"],
        ["Effect.life_damage",CATEGORY_DAMAGE,"EffectLifeDamage"],
        ["Effect.steal_absolute_shield",CATEGORY_OTHER,"EffectDefault"], # TODO: Effect.STEAL_ABSOLUTE_SHIELD
        ["Effect.nova_damage",CATEGORY_BUFF,"EffectNovaDamage"],
        ["Effect.raw_buff_mp",CATEGORY_MP_DEBUFF,"EffectRawBuffMP"],
        ["Effect.raw_buff_tp",CATEGORY_BUFF,"EffectRawBuffTP"],
        ["Effect.poison_to_science",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.damage_to_absolute_shield",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.damage_to_strength",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.nova_damage_to_magic",CATEGORY_OTHER,"EffectDefault"], 
        ["Effect.raw_absolute_shield",CATEGORY_PROTECTION,"EffectRawAbsoluteShield"],
        ["Effect.raw_buff_strength",CATEGORY_BUFF,"EffectRawBuffStrength"],
        ["Effect.raw_buff_magic",CATEGORY_BUFF,"EffectRawBuffMagic"],
        ["Effect.raw_buff_science",CATEGORY_BUFF,"EffectRawBuffScience"],
        ["Effect.buff_agility",CATEGORY_BUFF,"EffectBuffAgility"],
        ["Effect.raw_buff_resistance",CATEGORY_BUFF,"EffectRawBuffResistance"],
        ["Effect.propagation",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.raw_buff_wisdom",CATEGORY_BUFF,"EffectRawBuffWisdom"],
        ["Effect.nova_vitality",CATEGORY_BUFF,"EffectNovaVitality"],
        ["Effect.attract",CATEGORY_MOVE,"EffectDefault"],
        ["Effect.shackle_agility",CATEGORY_DEBUFF,"EffectShackleAgility"],
        ["Effect.shackle_wisdom",CATEGORY_DEBUFF,"EffectShackleWisdom"],
        ["Effect.remove_shackles",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.moved_to_mp",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.push",CATEGORY_MOVE,"EffectDefault"],
        ["Effect.raw_buff_power",CATEGORY_BUFF,"EffectRawBuffPower"],
        ["Effect.repel",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.raw_relative_shield",CATEGORY_PROTECTION,"EffectRawRelativeShield"],
        ["Effect.ally_killed_to_agility",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.kill_to_tp",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.raw_heal",CATEGORY_HEAL,"EffectRawHeal"],
        ["Effect.critical_to_heal",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.add_state",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.exasperation", CATEGORY_OTHER,"EffectDefault"],
        ["Effect.steal_life", CATEGORY_OTHER, "EffectDefault"],
        ["Effect.multiply_stats",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.damage_to_resistance",CATEGORY_OTHER,"EffectDefault"], # passif
        ["Effect.superinfection",CATEGORY_OTHER,"EffectDefault"],
        ["Effect.raw_shackle_strength",CATEGORY_OTHER,"EffectDefault"],
    ]

    ##
    # getEffectsInfo
    ##
    @classmethod
    def getEffectsInfo(cls, effectType: int) -> list[str]:
        """Permet l acces a la list BoardEffect.__CATEGORY_TRANSLATOR sans erreur"""
        if effectType >= len(cls.__CATEGORY_TRANSLATOR):
            Debug.log(f"BoardEffect.getEffectsInfo: type ({effectType}) inconnu",Color.RED)
            Registers.set(f"({effectType}) BoardEffect.getEffectsInfo", f"type ({effectType}) inconnu");
            return cls.__CATEGORY_TRANSLATOR[0]
        return cls.__CATEGORY_TRANSLATOR[effectType]
    
    ##
    # checkData
    ##
    @classmethod
    def checkData(cls) -> None:
        """Verifie si tous les effets du jeu sont bien coder dans le moteur"""
        effectList:list[int] = Effect.getAll()
        for effectType in effectList:
            print(cls.getEffectsInfo(effectType)[0])
    
