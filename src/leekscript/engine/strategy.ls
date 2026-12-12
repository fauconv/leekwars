// @version:4
// @strict
include("effectresult.ls")
include("const.ls");
include("intercellinfo.ls")
include("cell.ls")
include("board.ls");
include("leek.ls");
include("tool.ls");
include("talk.ls")
include("effect.ls");
include("relativecell.ls")
include("round/round.ls");
include("round/cellround.ls")
include("round/leekround.ls");
include("round/toolround.ls");
include("round/action.ls");
include("effectfunctions.ls")
/***************************************************************************
 * Strategy
 ***************************************************************************/
class Strategy extends Objects {
  
  /**
   * isValide
   * @return true si cette strategy peut etre utiliser ce tour
   **/
  public static boolean isValide() {
    return true;
  }

  /**
   * apply
   * execute la strategy
   **/
  public boolean apply() {
    (gFirstRound) and (Talk.text = "Je n'ai pas été codé pour ce format de combat, donc je bouge pas et toc !");
  }
}
    