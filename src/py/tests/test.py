from leekwars.src.py.gamedebug import GD
from leekwars.src.py.engine.category import Category

GD.addOperation()
from typing import Final
GD.addOperation("typing")
from enum import StrEnum
GD.addOperation("enum")
class Test:
    LINE_DIRECTION:Final[list[str]] = [
        "top",
        "bottom",
        "left",
        "right",
    ]
GD.addOperation("constante")
class LineDirection(StrEnum):
    TOP = "top"
    BOTTOM = "bottom"
    LEFT = "left"
    RIGHT = "right"
GD.addOperation("type")
a = Test.LINE_DIRECTION[0]
GD.addOperation("constante use")
a = LineDirection.TOP
GD.addOperation("type use")

MAX_COORD:Final[int]      = 18
MIN_COORD:Final[int]      = -17

GD.add(Fight.me)
GD.displayMethods(Fight.me)
GD.display()
