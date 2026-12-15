def lire_mesures(nom_fichier: str) -> list:
    fic = open(nom_fichier, "r")
    lignes = fic.readlines()
    fic.close()
    res = []
    for ligne in lignes:
        res.append(float(ligne.strip()))
    return res


def sauvegarder_mots(nom_fichier: str, mots: list) -> None:
    fic = open(nom_fichier, "w")
    for mot in mots:
        fic.write(mot + "\n")
    fic.close()


if __name__ == "__main__":
    import os
    import tempfile

    with tempfile.TemporaryDirectory() as tmp:
        f_mes = os.path.join(tmp, "mesures.txt")
        with open(f_mes, "w") as f:
            f.write("12.4\n15.1\n-3.5\n")
        assert lire_mesures(f_mes) == [12.4, 15.1, -3.5]

        f_mots = os.path.join(tmp, "mots.txt")
        sauvegarder_mots(f_mots, ["PCSI", "Python", "fichiers"])
        with open(f_mots, "r") as f:
            assert f.readlines() == ["PCSI\n", "Python\n", "fichiers\n"]
    print("fichiers_cours.py: OK")
