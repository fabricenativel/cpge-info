def simuler_tas_de_sable(n, nb_grains):
    """
    Simule l'évolution du tas de sable abélien sur une grille n x n
    en déposant nb_grains sur la case centrale (n // 2, n // 2).

    Renvoie :
      - grille : état stable final (matrice n x n)
      - nb_eboulements : nombre total d'éboulements (transferts de 4 grains)
      - grains_perdus : nombre de grains sortis de la grille
    """
    grille = [[0] * n for _ in range(n)]
    centre = n // 2
    grille[centre][centre] = nb_grains

    # Pile des cases potentiellement instables pour éviter de reparcourir
    # toute la grille à chaque itération
    en_pile = [[False] * n for _ in range(n)]
    pile = [(centre, centre)]
    en_pile[centre][centre] = True

    nb_eboulements = 0
    grains_perdus = 0
    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while pile:
        l, c = pile.pop()
        en_pile[l][c] = False
        val = grille[l][c]
        if val >= 4:
            # On effectue directement tous les éboulements disponibles sur (l, c)
            q = val // 4
            grille[l][c] = val % 4
            nb_eboulements += q
            for dl, dc in directions:
                nl, nc = l + dl, c + dc
                if 0 <= nl < n and 0 <= nc < n:
                    grille[nl][nc] += q
                    if grille[nl][nc] >= 4 and not en_pile[nl][nc]:
                        en_pile[nl][nc] = True
                        pile.append((nl, nc))
                else:
                    grains_perdus += q

    return grille, nb_eboulements, grains_perdus


def verifier_exemple():
    """Vérifie l'exemple de l'énoncé (grille 3x3 avec 16 grains)."""
    grille, nb_eb, perdus = simuler_tas_de_sable(3, 16)
    attendu = [
        [2, 1, 2],
        [1, 0, 1],
        [2, 1, 2],
    ]
    assert grille == attendu, f"Grille inattendue : {grille}"
    assert nb_eb == 9, f"Nombre d'éboulements inattendu : {nb_eb}"
    assert perdus == 4, f"Grains perdus inattendus : {perdus}"


if __name__ == "__main__":
    verifier_exemple()

    N_GRILLE = 51
    NB_GRAINS = 10_000
    grille, nb_eboulements, grains_perdus = simuler_tas_de_sable(N_GRILLE, NB_GRAINS)

    repartition = [sum(ligne.count(k) for ligne in grille) for k in range(4)]
    grains_restants = sum(k * repartition[k] for k in range(4))
    assert grains_restants + grains_perdus == NB_GRAINS

    print(f"Grille {N_GRILLE}x{N_GRILLE} avec {NB_GRAINS} grains au centre :")
    print(f"  1. Cases contenant exactement 3 grains : {repartition[3]}")
    print(f"  2. Grains sortis de la grille          : {grains_perdus}")
    print(f"  3. Nombre total d'éboulements          : {nb_eboulements}")
    print(f"  (Répartition complète 0/1/2/3 grains   : {repartition})")
