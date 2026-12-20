from leekwars.src.py.gamedebug import GD
from leekwars.src.py.engine.category import Category

l = [1,2,3,4,5,6]
GD.addOperation()
(a,b,c,d,e,f) = l
GD.addOperation("tuple")
a = l[0]
GD.addOperation("affect")

GD.display()