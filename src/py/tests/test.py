from leekwars.src.py.utils.gamedebug import GameDebug as GD
import inspect

class Toto:
    def __init__(self):
        self.tata = 2

a = Toto()

GD.add(element=dir(__builtins__))
GD.display()
