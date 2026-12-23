################################################################################### 
# Detection des propriétés non initialisées et 
# des propriétés non déclarées mais initialisées
##################################################################################
import ast
from dataclasses import dataclass, field
from pathlib import Path

DOSSIER_SRC = Path("leekwars/src/py/engine")


@dataclass
class InfoClasse:
    nom: str
    fichier: Path
    ligne: int
    bases: list[str] = field(default_factory=list[str])
    attributs_instance_declares: set[str] = field(default_factory=set[str])
    attributs_classe: set[str] = field(default_factory=set[str])
    attributs_inits: set[str] = field(default_factory=set[str])
    a_un_init: bool = False
    appelle_super_init: bool = False
    est_abstraite: bool = False
    ignorer: bool = False


def est_classvar(annotation: ast.expr) -> bool:
    """Vérifie si l'annotation est ClassVar ou ClassVar[...]."""
    if isinstance(annotation, ast.Name) and annotation.id == "ClassVar":
        return True
    if isinstance(annotation, ast.Subscript):
        if isinstance(annotation.value, ast.Name) and annotation.value.id == "ClassVar":
            return True
        if isinstance(annotation.value, ast.Attribute) and annotation.value.attr == "ClassVar":
            return True
    return False


def extraire_nom_base(base: ast.expr) -> str | None:
    """Extrait le nom d'une classe mère (ex: Parent ou module.Parent -> Parent)."""
    if isinstance(base, ast.Name):
        return base.id
    if isinstance(base, ast.Attribute):
        return base.attr
    if isinstance(base, ast.Subscript):  # Ex: Generic[T]
        return extraire_nom_base(base.value)
    return None


def a_decorateur(node: ast.FunctionDef | ast.AsyncFunctionDef, nom_dec: str) -> bool:
    """Vérifie si une fonction possède un décorateur donné (ex: abstractmethod)."""
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == nom_dec:
            return True
        if isinstance(dec, ast.Attribute) and dec.attr == nom_dec:
            return True
    return False


def extraire_info_classe(node: ast.ClassDef, fichier: Path) -> InfoClasse:
    info = InfoClasse(nom=node.name, fichier=fichier, ligne=node.lineno)

    # Ignorer les @dataclass
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "dataclass":
            info.ignorer = True
            return info
        if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name) and dec.func.id == "dataclass":
            info.ignorer = True
            return info

    # Détecter metaclass=ABCMeta
    for kw in node.keywords:
        if kw.arg == "metaclass" and extraire_nom_base(kw.value) == "ABCMeta":
            info.est_abstraite = True

    # Récupérer les classes mères (et détecter ABC)
    for base in node.bases:
        nom_base = extraire_nom_base(base)
        if nom_base:
            info.bases.append(nom_base)
            if nom_base in {"ABC", "ABCMeta"}:
                info.est_abstraite = True

    # 1. Inspecter le corps de la classe
    for item in node.body:
        if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
            nom = item.target.id
            if est_classvar(item.annotation) or item.value is not None:
                info.attributs_classe.add(nom)
            else:
                info.attributs_instance_declares.add(nom)
        elif isinstance(item, ast.Assign):
            for cible in item.targets:
                if isinstance(cible, ast.Name):
                    info.attributs_classe.add(cible.id)
        elif isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef)):
            if a_decorateur(item, "abstractmethod"):
                info.est_abstraite = True

    # 2. Inspecter __init__
    for item in node.body:
        if isinstance(item, ast.FunctionDef) and item.name == "__init__":
            info.a_un_init = True
            for sous_noeud in ast.walk(item):
                if isinstance(sous_noeud, ast.Call) and isinstance(sous_noeud.func, ast.Attribute):
                    if sous_noeud.func.attr == "__init__":
                        info.appelle_super_init = True

                # Cas : self.tata = 2
                if isinstance(sous_noeud, ast.Assign):
                    for cible in sous_noeud.targets:
                        if (
                            isinstance(cible, ast.Attribute)
                            and isinstance(cible.value, ast.Name)
                            and cible.value.id == "self"
                        ):
                            info.attributs_inits.add(cible.attr)

                # Cas : self.tata: int = 2
                elif isinstance(sous_noeud, ast.AnnAssign):
                    cible = sous_noeud.target
                    if (
                        isinstance(cible, ast.Attribute)
                        and isinstance(cible.value, ast.Name)
                        and cible.value.id == "self"
                    ):
                        info.attributs_instance_declares.add(cible.attr)
                        if sous_noeud.value is not None:
                            info.attributs_inits.add(cible.attr)

    return info


def resoudre_heritage(
    info: InfoClasse,
    catalogue: dict[str, list[InfoClasse]],
    visites: set[str] | None = None) -> tuple[set[str], set[str], set[str]]:
    """Retourne (tous_instance_declares, tous_attributs_classe, tous_inits_via_super)."""
    if visites is None:
        visites = set()
    if info.nom in visites:
        return set(), set(), set()
    visites.add(info.nom)

    declares = set(info.attributs_instance_declares)
    classes = set(info.attributs_classe)
    inits_parents: set[str] = set()

    for nom_base in info.bases:
        for parent in catalogue.get(nom_base, []):
            p_declares, p_classes, p_inits = resoudre_heritage(parent, catalogue, visites.copy())
            declares |= p_declares
            classes |= p_classes
            if info.appelle_super_init:
                inits_parents |= parent.attributs_inits | p_inits

    return declares, classes, inits_parents


def test_toutes_les_classes_sont_strictement_typees_et_initialisees() -> None:
    catalogue: dict[str, list[InfoClasse]] = {}
    toutes_les_classes: list[InfoClasse] = []

    # Passe 1 : Collecter toutes les classes du projet
    for fichier in DOSSIER_SRC.rglob("*.py"):
        print("Fichier testé: " + str(fichier))
        if any(part in {".venv", "venv", "tests", "__pycache__"} for part in fichier.parts):
            continue

        arbre = ast.parse(fichier.read_text(encoding="utf-8"), filename=str(fichier))
        for noeud in ast.walk(arbre):
            if isinstance(noeud, ast.ClassDef):
                info = extraire_info_classe(noeud, fichier)
                catalogue.setdefault(info.nom, []).append(info)
                toutes_les_classes.append(info)

    # Passe 2 : Vérifier chaque classe
    toutes_les_erreurs: list[str] = []

    for info in toutes_les_classes:
        if info.ignorer or not info.a_un_init:
            continue

        declares_herites, classes_heritees, inits_via_super = resoudre_heritage(info, catalogue)
        tous_declares = declares_herites | classes_heritees
        tous_inits = info.attributs_inits | inits_via_super

        # Vérification 1 : Tout attribut créé dans __init__ doit être typé (même dans une classe abstraite)
        non_types = info.attributs_inits - tous_declares
        if non_types:
            toutes_les_erreurs.append(
                f"{info.fichier}:{info.ligne} -> Classe '{info.nom}' : attributs créés dans __init__ sans type : {sorted(non_types)}"
            )

        # Vérification 2 : Uniquement sur les classes concrètes (non abstraites)
        if not info.est_abstraite:
            non_initialises = declares_herites - tous_inits
            if non_initialises:
                toutes_les_erreurs.append(
                    f"{info.fichier}:{info.ligne} -> Classe '{info.nom}' : attributs d'instance typés mais non initialisés dans __init__ : {sorted(non_initialises)}"
                )

    if toutes_les_erreurs:
        print("\n"+"\n".join(toutes_les_erreurs))
    else:
        print("Test Passed")
    Debug.pause()

test_toutes_les_classes_sont_strictement_typees_et_initialisees()