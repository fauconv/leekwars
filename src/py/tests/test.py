from leekwars.src.py.gamedebug import *
import math
import inspect


cellFrom = Field.cellFromXY(0,0)
cellTo = Field.cellFromXY(3,2)
GD.addOperation()
d = (cellFrom.x == cellTo.x or cellFrom.y == cellTo.y)
GD.addOperation(text="init2")
d = cellFrom.onSameLine(cellTo)
GD.addOperation(text="f-string")

GD.add(dir(Fight.me))

GD.display()
