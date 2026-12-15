"""Exemples d'utilisation du module othello_gui (style impératif pour le TP MinMax)."""

import othello_gui as oth

if __name__ == "__main__":
    # ------------------------------------------------------------------
    # 1) Humain contre Humain (joue à la souris jusqu'à la fermeture)
    # ------------------------------------------------------------------
    # partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=True)

    # ------------------------------------------------------------------
    # 2) Humain (Noir) contre programme/IA (Blanc)
    # ------------------------------------------------------------------
    # partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=False)
    #
    # while not partie.est_terminee():
    #     grille = partie.exporte()               # liste de listes (0, 1, 2)
    #     joueur = partie.joueur_courant()        # oth.BLANC (2) ici
    #     ligne, colonne = mon_ia(grille, joueur) # calcul du coup (aléatoire, minmax...)
    #     partie.joue(ligne, colonne)             # joue puis attend le clic de l'humain

    # ------------------------------------------------------------------
    # 3) Programme contre Programme (comparer deux heuristiques)
    # ------------------------------------------------------------------
    # partie = oth.cree_partie(taille=6, humain_noir=False, humain_blanc=False, delai=250)
    #
    # while not partie.est_terminee():
    #     grille = partie.exporte()
    #     if partie.joueur_courant() == oth.NOIR:
    #         l, c = ia_heuristique_1(grille, oth.NOIR)
    #     else:
    #         l, c = ia_heuristique_2(grille, oth.BLANC)
    #     partie.joue(l, c)

    # Lancement par défaut : Humain contre Humain 8x8
    oth.cree_partie(taille=8, humain_noir=True, humain_blanc=True)
