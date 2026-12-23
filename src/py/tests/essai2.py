from leekwars.src.py.gamedebug import GD
from typing import cast

l:list[str] = []
l2:str = ""

GD.addOperation()
GD.addOperation("zero")
mapping_el = cast(list[object], l)
GD.addOperation("str")

GD.display()