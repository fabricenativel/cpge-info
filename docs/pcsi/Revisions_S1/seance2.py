# Q3 : Fonction mystère
def mystere(n: int) -> int:
    assert n >= 1, "n doit être strictement positif"
    k = 0
    while n >= 2:
        n = n // 2
        k += 1
    return k


# Q5 : Fonction récursive à analyser
def nb_chiffres(n: int) -> int:
    if n < 10:
        return 1
    else:
        return 1 + nb_chiffres(n // 10)


# Q6a : Somme des carrés (récursive)
def somme_carres(n: int) -> int:
    if n == 0:
        return 0
    else:
        return n ** 2 + somme_carres(n - 1)


# Q6b : Étapes de Syracuse (récursive)
def etapes_syracuse(n: int) -> int:
    if n == 1:
        return 0
    elif n % 2 == 0:
        return 1 + etapes_syracuse(n // 2)
    else:
        return 1 + etapes_syracuse(3 * n + 1)


# Q7 : Vérification et montant d'un panier
def commande_valide(panier: dict, reserve: dict) -> bool:
    for art in panier:
        if art not in reserve or reserve[art] < panier[art]:
            return False
    return True


def montant_panier(panier: dict, prix: dict) -> float:
    total = 0.0
    for art in panier:
        total += panier[art] * prix[art]
    return total


# Q8 : Mise à jour en place de la réserve
def valider_achat(panier: dict, reserve: dict) -> None:
    assert commande_valide(panier, reserve)
    for art in panier:
        reserve[art] -= panier[art]
        if reserve[art] == 0:
            del reserve[art]


# Q9a : Articles sous un seuil minimal
def a_recommander(reserve: dict, seuil: int) -> dict:
    manque = {}
    for art in reserve:
        if reserve[art] < seuil:
            manque[art] = seuil - reserve[art]
    return manque


# Q9b : Liste des clients dont la commande est réalisable
def clients_servis(commandes: dict, reserve: dict) -> list:
    res = []
    for client in commandes:
        if commande_valide(commandes[client], reserve):
            res.append(client)
    return res


if __name__ == "__main__":
    # Q2 : Dictionnaire tarifs
    tarifs = {"cafe": 1.5, "the": 2.0, "jus": 3.0}
    assert ("jus" in tarifs) is True
    assert (2.0 in tarifs) is False
    tarifs["chocolat"] = 2.5
    tarifs["cafe"] = 1.8
    del tarifs["the"]
    assert tarifs == {"cafe": 1.8, "jus": 3.0, "chocolat": 2.5}

    # Q3 & Q4 : mystere
    try:
        mystere(0)
        assert False
    except AssertionError:
        pass
    assert mystere(1) == 0
    assert mystere(8) == 3
    assert mystere(25) == 4

    # Q5 : nb_chiffres
    assert nb_chiffres(0) == 1
    assert nb_chiffres(7) == 1
    assert nb_chiffres(508) == 3

    # Q6 : récursivité
    assert somme_carres(0) == 0
    assert somme_carres(4) == 30
    assert etapes_syracuse(1) == 0
    assert etapes_syracuse(4) == 2
    assert etapes_syracuse(6) == 8

    # Q7, Q8, Q9 : magasin
    prix = {"stylo": 1.5, "cahier": 3.0, "regle": 2.0}
    reserve = {"stylo": 10, "cahier": 4, "regle": 2}
    p1 = {"stylo": 3, "cahier": 2}
    p2 = {"stylo": 2, "gomme": 1}
    p3 = {"regle": 2, "stylo": 4}
    assert commande_valide(p1, reserve) is True
    assert commande_valide(p2, reserve) is False
    assert montant_panier(p1, prix) == 10.5

    assert a_recommander(reserve, 5) == {"cahier": 1, "regle": 3}
    commandes = {"Alice": p1, "Bob": p2, "Chloe": p3}
    assert clients_servis(commandes, reserve) == ["Alice", "Chloe"]

    valider_achat(p3, reserve)
    assert reserve == {"stylo": 6, "cahier": 4}
    assert "regle" not in reserve

    print("SEANCE 2: ALL ASSERTIONS PASSED")
