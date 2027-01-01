# SPDX-License-Identifier: GPL-2.0-only
# Copyright (c) 2026 FauconV

from typing import Any

class Entity:
    turnOrder:int
    name:str
    id:int
    weapons:list[Weapon]
    chips:list[Chip]
    alive:bool
    tp:int
    maxLife:int
    life:int
    resistance:int
    agility:int
    strength:int
    magic:int
    science:int
    wisdom:int
    absoluteShield:int
    relativeShield:int
    damageReturn:int
    mp:int
    power:int
    cell:Cell
    weapon:Weapon | None
    effects:list[Effect]

    def moveToward(self, target: Cell | Entity | int, mp: int = 0) -> int: ...

class Leek(Entity): ...

class Turret(Entity): ...

class Bulb(Entity): ...

class Chest(Entity): ...

class Mob(Entity): ...

class Me(Entity):
    def setWeapon(self, weapon: Weapon | int) -> bool: ...

class Cell:
    obstacle:bool
    id:int

    def distance(self, target:Cell | Entity | int) -> int: ...

    def onSameLine(self, target: Cell | Entity | int) -> bool: ...

    def path(self,
             target: Cell | Entity | int,
             ignoredCells: (Cell | Entity | int) = -1) -> list[Cell]: ...

class Item:
    name:str
    id:int
    needsLos:bool
    cost:int
    maxUses:int
    launchType:int
    minRange:int
    maxRange:int
    features:list[Feature]
    area:int

    class LaunchType:
        LINE:int
        DIAGONAL:int
        CIRCLE:int

    class Area:
        POINT:int
        ALLIES:int
        ENEMIES:int
        FIRST_INLINE:int
        LASER_LINE:int
        X_3:int
        X_2:int
        X_1:int
        SQUARE_2:int
        SQUARE_1:int
        CIRCLE_3:int
        CIRCLE_2:int
        CIRCLE_1:int
        PLUS_3:int
        PLUS_2:int
        PLUS_1:int
        PERPENDICULAR_LINE:int

class Weapon(Item):
    shotgun:Weapon
    magnum:Weapon

class Chip(Item):
    currentCooldown:int
    cooldown:int
    leatherBoots:Chip

class Effect:
    raw:list[int | bool]
    type:int

    @classmethod
    def getAll(cls) -> list[int]: ...

    class Target:
        ALLIES:int
        CASTER:int
        ENEMIES:int
        NON_SUMMONS:int
        SUMMONS:int

    class Modifier:
        IRREDUCTIBLE:int
        MULTIPLIED_BY_TARGETS:int
        NOT_REPLACEABLE:int
        ON_CASTER:int
        STACKABLE:int

class Feature:
    raw:list[int]

Registers: Any
Debug: Any
Field: Any
Fight: Any
System: Any
Color: Any
