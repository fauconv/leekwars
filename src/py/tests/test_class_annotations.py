#######################################################################################
# script pour pytest
#######################################################################################

import ast
from pathlib import Path

DOSSIER_SRC = Path("engine")  # Remplacez par le dossier de votre code


def est_classvar(annotation: ast.expr) -> bool:
    """Vérifie si l'annotation est du type ClassVar ou ClassVar[...]."""
    if isinstance(annotation, ast.Name) and annotation.id == "ClassVar":
        return True
    if isinstance(annotation, ast.Subscript):
        if isinstance(annotation.value, ast.Name) and annotation.value.id == "ClassVar":
            return True
        if isinstance(annotation.value, ast.Attribute) and annotation.value.attr == "ClassVar":
            return True
    return False


def analyser_classe(node: ast.ClassDef) -> list[str]:
    erreurs: list[str] = []

    # Ignorer les @dataclass ou NamedTuple
    for dec in node.decorator_list:
        if isinstance(dec, ast.Name) and dec.id == "dataclass":
            return []
        if isinstance(dec, ast.Call) and isinstance(dec.func, ast.Name) and dec.func.id == "dataclass":
            return []

    attributs_instance_declares: set[str] = set()
    attributs_classe: set[str] = set()

    # 1. Inspecter les déclarations au niveau de la classe
    for item in node.body:
        if isinstance(item, ast.AnnAssign) and isinstance(item.target, ast.Name):
            nom = item.target.id
            # Si c'est un ClassVar OU s'il a déjà une valeur par défaut (= ...), c'est un attribut de classe
            if est_classvar(item.annotation) or item.value is not None:
                attributs_classe.add(nom)
            else:
                attributs_instance_declares.add(nom)
        # Cas d'un attribut de classe non typé avec une valeur (ex: MAX = 10)
        elif isinstance(item, ast.Assign):
            for cible in item.targets:
                if isinstance(cible, ast.Name):
                    attributs_classe.add(cible.id)

    # 2. Inspecter les assignations à `self` dans __init__
    attributs_inits: set[str] = set()
    a_un_init = False

    for item in node.body:
        if isinstance(item, ast.FunctionDef) and item.name == "__init__":
            a_un_init = True
            for sous_noeud in ast.walk(item):
                # Cas : self.tata = 2
                if isinstance(sous_noeud, ast.Assign):
                    for cible in sous_noeud.targets:
                        if (
                            isinstance(cible, ast.Attribute)
                            and isinstance(cible.value, ast.Name)
                            and cible.value.id == "self"
                        ):
                            attributs_inits.add(cible.attr)
                # Cas : self.tata: int = 2
                elif isinstance(sous_noeud, ast.AnnAssign):
                    cible = sous_noeud.target
                    if (
                        isinstance(cible, ast.Attribute)
                        and isinstance(cible.value, ast.Name)
                        and cible.value.id == "self"
                    ):
                        attributs_instance_declares.add(cible.attr)
                        if sous_noeud.value is not None:
                            attributs_inits.add(cible.attr)

    if not a_un_init:
        return []

    # 3. Comparer (en excluant les attributs de classe connus)
    tous_declares = attributs_instance_declares | attributs_classe
    non_types = attributs_inits - tous_declares
    non_initialises = attributs_instance_declares - attributs_inits

    if non_types:
        erreurs.append(f"Classe '{node.name}' : attributs créés dans __init__ sans type : {sorted(non_types)}")
    if non_initialises:
        erreurs.append(f"Classe '{node.name}' : attributs d'instance typés mais non initialisés dans __init__ : {sorted(non_initialises)}")

    return erreurs


def test_toutes_les_classes_sont_strictement_typees_et_initialisees() -> None:
    toutes_les_erreurs: list[str] = []

    for fichier in DOSSIER_SRC.rglob("*.py"):
        if any(part in {".venv", "venv", "tests", "__pycache__"} for part in fichier.parts):
            continue

        arbre = ast.parse(fichier.read_text(encoding="utf-8"), filename=str(fichier))
        for noeud in ast.walk(arbre):
            if isinstance(noeud, ast.ClassDef):
                for err in analyser_classe(noeud):
                    toutes_les_erreurs.append(f"{fichier}:{noeud.lineno} -> {err}")

    assert not toutes_les_erreurs, "\n" + "\n".join(toutes_les_erreurs)