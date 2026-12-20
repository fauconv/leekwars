// @version:4
// @strict
/**************************************************************************
 * debug
 **************************************************************************/
global boolean EFFECT_DEBUG = false
global boolean ACTION_DEBUG = true
global boolean BASIC_STRATEGY_DEBUG = true

include("utils/gamedebug.leek")
//include("utils/gamenodebug.leek")

/**************************************************************************
 * strategy files
 **************************************************************************/
include("engine/strategy.leek")
include("strategies/basicstrategy/basicstrategy.leek")

/**************************************************************************
 * init
 **************************************************************************/
global Strategy gStrategy = new Strategy()
if(!gBoardInit) {
  if(!(gBoardInit = Board.init())) {
    debugC("Initialisation en 2 temps",COLOR_BLUE)
    end()
    return
  }
  // strategies
  if(BasicStrategy.isValide()) gStrategy = new BasicStrategy()
  else gStrategy = new Strategy()
} else {
  Board.update()
}

/*******************************************************
 * main
 *******************************************************/
gStrategy.apply()
Board.currentRound.update()
Board.clean()
end()

/*********************************************************
 * end
 *********************************************************/
function end() => void {
  Talk.talk();
  GameDebug.display();
  if(gFirstRound) {
    gFirstRound = false;
    gSecondRound = true;
  } else {
    gSecondRound = false;
  }
}
