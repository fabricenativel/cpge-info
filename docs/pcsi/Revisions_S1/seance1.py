from random import choice

# Q8 : Tirages avec choice
face = choice(["Pile", "Face"])
tirages = [choice(["Pile", "Face"]) for k in range(30)]


# Q9 : Somme des entiers contenus dans un fichier texte
def somme_fichier(nom: str) -> int:
    f = open(nom, "r")
    lignes = f.readlines()
    f.close()
    total = 0
    for ligne in lignes:
        total += int(ligne.strip())
    return total


# Q10 : Écriture d'une liste de chaînes dans un fichier texte
def ecrire_lignes(nom: str, lignes: list) -> None:
    f = open(nom, "w")
    for ch in lignes:
        f.write(ch + "\n")
    f.close()


if __name__ == "__main__":
    import os, tempfile

    # Vérification Q2 (expressions)
    assert 23 // 4 == 5 and type(23 // 4) is int
    assert 23 / 4 == 5.75 and type(23 / 4) is float
    assert 23 % 4 == 3 and type(23 % 4) is int
    assert "ab" * 3 == "ababab" and type("ab" * 3) is str
    assert "python"[1:4] == "yth" and type("python"[1:4]) is str
    assert (7 % 2 == 1 and 3 > 5) is False

    # Vérification Q3 (range)
    assert list(range(4)) == [0, 1, 2, 3]
    assert list(range(3, 12, 3)) == [3, 6, 9]
    assert list(range(8, 1, -2)) == [8, 6, 4, 2]

    # Vérification Q4 (listes)
    L = [10, 20, 30, 40, 50]
    assert L[-1] == 50
    assert L[1:4] == [20, 30, 40]
    x = L.pop()
    L.append(x // 2)
    assert x == 50 and L == [10, 20, 30, 40, 25]

    # Vérification Q5 (mutabilité)
    a = [1, 2, 3]
    b = a
    b[1] = 99
    assert a == [1, 99, 3]
    c = a.copy()
    c[0] = -1
    assert a == [1, 99, 3]

    # Vérification Q6 (créations)
    assert [k ** 3 for k in range(1, 11)] == [1, 8, 27, 64, 125, 216, 343, 512, 729, 1000]
    assert [2 * k for k in range(11)] == [0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20]
    assert [0] * 12 == [0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0]

    # Vérification Q8 (choice)
    assert face in ("Pile", "Face")
    assert len(tirages) == 30 and all(t in ("Pile", "Face") for t in tirages)

    # Vérification Q9 & Q10 (fichiers)
    with tempfile.TemporaryDirectory() as tmp:
        p1 = os.path.join(tmp, "entiers.txt")
        ecrire_lignes(p1, ["12", "-5", "8", "10"])
        assert somme_fichier(p1) == 25
        ecrire_lignes(p1, ["42"])
        assert somme_fichier(p1) == 42

    print("SEANCE 1: ALL ASSERTIONS PASSED")
