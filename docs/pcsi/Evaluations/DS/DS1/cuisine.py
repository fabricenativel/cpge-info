def est_realisable(recette: dict, stock: dict) -> bool:
    for ingredient in recette:
        if ingredient not in stock or stock[ingredient] < recette[ingredient]:
            return False
    return True


def nb_max(recette: dict, stock: dict) -> int:
    assert len(recette) > 0, "La recette doit être non vide"
    mini = None
    for ingredient in recette:
        if ingredient not in stock:
            return 0
        qte = stock[ingredient] // recette[ingredient]
        if mini is None or qte < mini:
            mini = qte
    return mini


def preparer(recette: dict, stock: dict) -> None:
    assert est_realisable(recette, stock), "Stock insuffisant pour cette recette"
    for ingredient in recette:
        stock[ingredient] -= recette[ingredient]
        if stock[ingredient] == 0:
            del stock[ingredient]


def liste_courses(recette: dict, stock: dict, k: int) -> dict:
    assert k >= 1, "k doit être supérieur ou égal à 1"
    courses = {}
    for ingredient in recette:
        besoin = k * recette[ingredient]
        if ingredient in stock:
            dispo = stock[ingredient]
        else:
            dispo = 0
        if besoin > dispo:
            courses[ingredient] = besoin - dispo
    return courses


def recettes_possibles(livre: dict, stock: dict) -> list:
    res = []
    for nom_plat in livre:
        if est_realisable(livre[nom_plat], stock):
            res.append(nom_plat)
    return res


if __name__ == "__main__":
    stock = {"farine": 1000, "sucre": 300, "oeufs": 6, "beurre": 250}
    crepes = {"farine": 250, "oeufs": 3, "lait": 500}
    quatre_quarts = {"farine": 200, "sucre": 200, "oeufs": 4, "beurre": 200}

    assert est_realisable(crepes, stock) is False
    assert est_realisable(quatre_quarts, stock) is True

    assert nb_max(crepes, stock) == 0
    assert nb_max(quatre_quarts, stock) == 1
    assert nb_max({"farine": 200, "sucre": 100}, stock) == 3

    assert liste_courses(quatre_quarts, stock, 2) == {
        "sucre": 100,
        "oeufs": 2,
        "beurre": 150,
    }
    assert liste_courses(crepes, stock, 1) == {"lait": 500}
    assert liste_courses(quatre_quarts, stock, 1) == {}

    livre = {"crepes": crepes, "quatre_quarts": quatre_quarts}
    assert recettes_possibles(livre, stock) == ["quatre_quarts"]

    stock_copie = stock.copy()
    preparer(quatre_quarts, stock_copie)
    assert stock_copie == {"farine": 800, "sucre": 100, "oeufs": 2, "beurre": 50}

    stock_exact = {"farine": 200, "sucre": 200, "oeufs": 4, "beurre": 200}
    preparer(quatre_quarts, stock_exact)
    assert stock_exact == {}

    print("cuisine.py: OK")
