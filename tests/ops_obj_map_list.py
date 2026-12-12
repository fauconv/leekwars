from ..src.python.utils.gamedebug import GameDebug

GameDebug.addOperation(text="init")
print("coucou")
GameDebug.addOperation(text="vide")
GameDebug.addOperation(text="vide2")

GameDebug.display()