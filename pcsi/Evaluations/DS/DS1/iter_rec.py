def heron_iter(n: int) -> float:
    assert n >= 0, "n doit être positif ou nul"
    u = 2.0
    for _ in range(n):
        u = 0.5 * (u + 2 / u)
    return u


def heron_rec(n: int) -> float:
    assert n >= 0, "n doit être positif ou nul"
    if n == 0:
        return 2.0
    else:
        prec = heron_rec(n - 1)
        return 0.5 * (prec + 2 / prec)


def total_iter(panier: list, prix: dict) -> float:
    total = 0.0
    for article in panier:
        total += prix[article]
    return total


def total_rec(panier: list, prix: dict) -> float:
    if len(panier) == 0:
        return 0.0
    else:
        return prix[panier[0]] + total_rec(panier[1:], prix)


def compter_articles(panier: list) -> dict:
    compte = {}
    for article in panier:
        if article in compte:
            compte[article] += 1
        else:
            compte[article] = 1
    return compte


if __name__ == "__main__":
    from math import isclose, sqrt

    assert heron_iter(0) == 2.0 and heron_rec(0) == 2.0
    assert isclose(heron_iter(1), 1.5) and isclose(heron_rec(1), 1.5)
    assert isclose(heron_iter(2), 17 / 12) and isclose(heron_rec(2), 17 / 12)
    assert isclose(heron_iter(3), 577 / 408) and isclose(heron_rec(3), 577 / 408)
    assert isclose(heron_iter(6), sqrt(2), rel_tol=1e-12)
    assert isclose(heron_rec(6), sqrt(2), rel_tol=1e-12)

    prix = {"pain": 1.2, "lait": 1.5, "pomme": 0.6, "oeufs": 2.4, "beurre": 2.1}
    panier = ["pain", "lait", "pain", "pomme"]
    assert isclose(total_iter([], prix), 0.0)
    assert isclose(total_rec([], prix), 0.0)
    assert isclose(total_iter(panier, prix), 4.5)
    assert isclose(total_rec(panier, prix), 4.5)
    assert compter_articles([]) == {}
    assert compter_articles(panier) == {"pain": 2, "lait": 1, "pomme": 1}
    print("ALL HERON & TICKET ASSERTIONS PASSED")
