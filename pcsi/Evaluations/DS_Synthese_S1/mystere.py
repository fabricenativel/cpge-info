def mystere(n: int) -> int:
    assert n >= 0, "n doit être positif ou nul"
    s = 0
    while n > 0:
        s = s + n % 10
        n = n // 10
    return s


def somme_chiffres_rec(n: int) -> int:
    assert n >= 0, "n doit être positif ou nul"
    if n < 10:
        return n
    return n % 10 + somme_chiffres_rec(n // 10)


def racine_numerique(n: int) -> int:
    assert n >= 0, "n doit être positif ou nul"
    if n < 10:
        return n
    return racine_numerique(somme_chiffres_rec(n))


if __name__ == "__main__":
    assert mystere(0) == 0
    assert mystere(8) == 8
    assert mystere(4075) == 16
    assert mystere(999) == 27

    assert somme_chiffres_rec(0) == 0
    assert somme_chiffres_rec(8) == 8
    assert somme_chiffres_rec(4075) == 16

    assert racine_numerique(0) == 0
    assert racine_numerique(7) == 7
    assert racine_numerique(4075) == 7
    assert racine_numerique(999) == 9
    print("mystere.py: OK")
