class GameDebug:
    __str = ""
    __opt = System.operations
    __ram = System.usedRAM

    @classmethod
    def displayOpt(cls, txt = ""):
        opt = System.operations
        print(txt +": "+str(opt-GameDebug.__opt-9))
        GameDebug.__opt = System.operations

GameDebug.displayOpt("init")
GameDebug.displayOpt("vide")
GameDebug.displayOpt("vide2")
Debug.pause()
