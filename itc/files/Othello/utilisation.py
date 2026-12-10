import othello_gui as oth
import random

dim = 8
DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),(0, -1),  (0, 1), (1, -1), (1, 0), (1, 1)]



def dans_grille(l, c):
    return 0 <= l <dim and 0 <= c < dim

def est_valide(lig, col):
    grille = partie.exporte()
    if grille[lig][col]!=oth.VIDE:
        return False
    if partie.joueur_courant() == oth.BLANC:
        opposant = oth.NOIR
    else:
        opposant = oth.BLANC
    for dl, dc in DIRECTIONS:
        dlig = lig + dl 
        dcol = col + dc
        nbadv = 0
        while dans_grille(dlig, dcol) and grille[dlig][dcol]==opposant:
            dlig += dl
            dcol += dc
            nbadv += 1
        if nbadv>0 and dans_grille(dlig,dcol) and grille[dlig][dcol]==partie.joueur_courant():
            return True
    return False    

def coups_possibles():
    cp = [(i,j) for i in range(dim) for j in range(dim) if est_valide(i,j)]
    return cp

def random_play():
    return random.choice(coups_possibles())

partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=False)
while not partie.est_terminee():
    ligne, colonne = random_play()
    partie.joue(ligne, colonne)