from leekwars.src.py.gamedebug import *


GD.addOperation()
GD.addOperation(text="init2")
a = ["toto"] * 100
GD.addOperation(text="f-string")
a = ["toto","toto","toto","toto","toto","toto","toto","toto","toto","toto"]
GD.addOperation(text="str")
a = ["toto" for _ in range(100)]
GD.addOperation(text="str2")

GD.display()
