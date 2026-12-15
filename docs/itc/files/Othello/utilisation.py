import othello_gui as oth
import random
from math import inf

dim = 8
DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1),(0, -1),  (0, 1), (1, -1), (1, 0), (1, 1)]



def dans_grille(l, c):
    return 0 <= l <dim and 0 <= c < dim

def est_valide(grille, joueur, lig, col):
    if grille[lig][col]!=oth.VIDE:
        return False
    if joueur == oth.BLANC:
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
        if nbadv>0 and dans_grille(dlig,dcol) and grille[dlig][dcol]==joueur:
            return True
    return False  

  
def coups_possibles(grille, joueur):
    cp = [(i,j) for i in range(dim) for j in range(dim) if est_valide(grille, joueur, i,j)]
    return cp


def joue_coup(grille, joueur, lig, col):
    '''Renvoie le nouvel état du jeu après avoir joué un coup (supposé valide)'''
    nouv_grille = [l.copy() for l in grille]
    nouv_grille[lig][col] = joueur
    adv = trouve_adversaire(joueur)
    for (dl, dc) in DIRECTIONS:
        a_retourner = []
        dlig = lig + dl 
        dcol = col + dc
        while dans_grille(dlig, dcol) and nouv_grille[dlig][dcol]==adv:
            a_retourner.append((dlig,dcol))
            dlig += dl
            dcol += dc
        if dans_grille(dlig, dcol) and nouv_grille[dlig][dcol]==joueur:
            for l, c in a_retourner:
                nouv_grille[l][c]=joueur
    return nouv_grille


def trouve_adversaire(j):
    if j==oth.BLANC:
        return oth.NOIR
    return oth.BLANC

def heuristique(grille, joueur):
    '''Renvoie la valeur de l'heuristique pour le joueur sur la grille'''
    n = len(grille)
    h = 0
    adversaire = trouve_adversaire(joueur)
    # +1 pour chaque pion du joueur et -1 pour chaque pion adverse
    for i in range(n):
        for j in range(n):
            if grille[i][j]==joueur:
                h += 1
            if grille[i][j]==adversaire:
                h += -1
    # +50 si on a l'un des coins et -50 si c'est l'adversaire
    coins = [(0,0), (0, n-1), (n-1, 0), (n-1, n-1)]
    for l,c in coins:
        if grille[l][c]==joueur:
            h += 50
        elif grille[l][c]==adversaire:
            h-=50
    #Si on occupe le voisin d'un coin **encore vide**, l'adversaire pourra jouer sur ce coin : -25
        else: #Le coin est forcement vide, il ne faut pas jouer les cases adjacentes
            for dl, dc in DIRECTIONS:
                if dans_grille(l+dl, c+dc) and grille[l+dl][c+dc]==joueur:
                    h = h -25
                if dans_grille(l+dl, c+dc) and grille[l+dl][c+dc]==adversaire:
                    h = h + 25
    return h


partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=False)
while not partie.est_terminee():
    if partie.joueur_courant==oth.NOIR:
        ligne, colonne = minmax(3, partie.joueur_courant())
        partie.joue(ligne, colonne)