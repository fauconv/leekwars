from leekwars.src.py.utils.gamedebug import GameDebug as GD


element = [1,2,2,2,2,2,2,2,2,2,2,2]

GD.addOperation(text="Init", short=True)
for key in range(len(element)):
    a = element[key]
GD.addOperation(text="\nCreation avec 1 element", short=True)
for key, value in enumerate(element):
    a = value
GD.addOperation(text="\nCreation avec 1 element", short=True)


GD.display()
Debug.pause()