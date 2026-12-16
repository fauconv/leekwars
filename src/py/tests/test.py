from leekwars.src.py.gamedebug import *

class Toto:
    def __init__(self):
        self.tata = 2

a = Toto()

GD.add(element=dir(__builtins__))
GD.display()
