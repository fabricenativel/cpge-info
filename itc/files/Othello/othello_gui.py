"""Module d'interface graphique (Tkinter) pour le jeu Othello / Reversi.

Conçu pour les TP d'Informatique Tronc Commun en CPGE (algorithme MinMax).

Conventions de la grille (liste de listes d'entiers, taille n x n paire >= 4) :
    - VIDE  = 0  (case vide)
    - NOIR  = 1  (joueur Noir, commence par défaut)
    - BLANC = 2  (joueur Blanc)
    - grille[ligne][colonne] avec 0 <= ligne < n et 0 <= colonne < n.

Utilisation typique :
    import othello_gui as oth

    # 1) Humain contre Humain :
    partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=True)

    # 2) Humain (Noir) contre IA (Blanc) :
    partie = oth.cree_partie(taille=8, humain_noir=True, humain_blanc=False)
    while not partie.est_terminee():
        grille = partie.exporte()
        ligne, colonne = mon_ia(grille, partie.joueur_courant())
        partie.joue(ligne, colonne)

API publique :
    - Constantes : VIDE, NOIR, BLANC
    - cree_partie(...)        : crée la fenêtre et renvoie un objet Partie
    - Partie.exporte()        : renvoie la grille courante (list[list[int]])
    - Partie.joue(lig, col)   : joue un coup et met à jour l'interface
    - Partie.joueur_courant() : renvoie NOIR (1) ou BLANC (2)
    - Partie.est_terminee()   : True si la partie est finie ou la fenêtre fermée
    - Partie.ferme()          : ferme la fenêtre graphique
"""

from __future__ import annotations

import tkinter as tk
from typing import Optional, Tuple

__all__ = [
    "VIDE",
    "NOIR",
    "BLANC",
    "cree_partie",
    "Partie",
]

VIDE = 0
NOIR = 1
BLANC = 2

_DIRECTIONS = (
    (-1, -1), (-1, 0), (-1, 1),
    (0, -1),           (0, 1),
    (1, -1),  (1, 0),  (1, 1),
)

Grille = list[list[int]]
Coup = Tuple[int, int]


# ==============================================================================
# Règles internes d'Othello (privées : les élèves codent leurs propres fonctions)
# ==============================================================================

def _adversaire(joueur: int) -> int:
    return BLANC if joueur == NOIR else NOIR


def _copier_grille(grille: Grille) -> Grille:
    return [ligne[:] for ligne in grille]


def _creer_grille_initiale(taille: int = 8) -> Grille:
    if not isinstance(taille, int) or isinstance(taille, bool) or taille < 4 or taille % 2 != 0:
        raise ValueError("La taille du plateau doit être un entier pair >= 4 (ex. 6 ou 8).")
    grille = [[VIDE] * taille for _ in range(taille)]
    m = taille // 2
    grille[m - 1][m - 1] = BLANC
    grille[m][m] = BLANC
    grille[m - 1][m] = NOIR
    grille[m][m - 1] = NOIR
    return grille


def _pions_retournes(grille: Grille, joueur: int, lig: int, col: int) -> list[Coup]:
    n = len(grille)
    if not (0 <= lig < n and 0 <= col < n) or grille[lig][col] != VIDE:
        return []
    adv = _adversaire(joueur)
    retournes: list[Coup] = []
    for dl, dc in _DIRECTIONS:
        chemin: list[Coup] = []
        i, j = lig + dl, col + dc
        while 0 <= i < n and 0 <= j < n and grille[i][j] == adv:
            chemin.append((i, j))
            i += dl
            j += dc
        if chemin and 0 <= i < n and 0 <= j < n and grille[i][j] == joueur:
            retournes.extend(chemin)
    return retournes


def _coups_legaux(grille: Grille, joueur: int) -> list[Coup]:
    n = len(grille)
    coups: list[Coup] = []
    for i in range(n):
        for j in range(n):
            if grille[i][j] == VIDE and _pions_retournes(grille, joueur, i, j):
                coups.append((i, j))
    return coups


def _appliquer_coup(grille: Grille, joueur: int, lig: int, col: int) -> bool:
    retournes = _pions_retournes(grille, joueur, lig, col)
    if not retournes:
        return False
    grille[lig][col] = joueur
    for i, j in retournes:
        grille[i][j] = joueur
    return True


def _compter_pions(grille: Grille) -> Tuple[int, int]:
    noirs = 0
    blancs = 0
    for ligne in grille:
        for val in ligne:
            if val == NOIR:
                noirs += 1
            elif val == BLANC:
                blancs += 1
    return noirs, blancs


# ==============================================================================
# Classe Partie : interface graphique pilotée de façon impérative
# ==============================================================================

class Partie:
    """Partie d'Othello avec interface graphique Tkinter.

    Fonctionnement :
        - Lorsque c'est au tour d'un joueur humain, la fenêtre attend son clic souris.
        - Lorsque c'est au tour d'un joueur non humain, la main est rendue au script
          Python, qui peut récupérer la grille avec ``partie.exporte()`` puis jouer
          un coup avec ``partie.joue(ligne, colonne)``.
    """

    _COULEUR_FOND = "#1f2428"
    _COULEUR_PLATEAU = "#1e7a44"
    _COULEUR_CASE_ALT = "#1b703e"
    _COULEUR_GRILLE = "#114828"
    _COULEUR_NOIR = "#151515"
    _COULEUR_NOIR_REFLET = "#3a3a3a"
    _COULEUR_BLANC = "#f4f4f2"
    _COULEUR_BLANC_BORD = "#bdbdb8"
    _COULEUR_COUP_LEGAL = "#d4f5a2"
    _COULEUR_DERNIER_COUP = "#f5b041"

    def __init__(
        self,
        taille: int = 8,
        humain_noir: bool = True,
        humain_blanc: bool = True,
        delai: int = 300,
        afficher_coups: bool = True,
        titre: str = "Othello",
        attendre_fin: bool = True,
    ) -> None:
        if delai < 0:
            raise ValueError("delai doit être un entier positif ou nul (en ms).")

        self._grille_depart = _creer_grille_initiale(taille)
        self.taille = taille
        self._humains: dict[int, bool] = {
            NOIR: bool(humain_noir),
            BLANC: bool(humain_blanc),
        }
        self._delai = int(delai)
        self._attendre_fin = bool(attendre_fin)

        self._grille: Grille = _copier_grille(self._grille_depart)
        self._joueur: int = NOIR
        self._historique: list[Tuple[Grille, int, Optional[Coup]]] = []
        self._dernier_coup: Optional[Coup] = None
        self._partie_terminee: bool = False
        self._en_pause: bool = False
        self._en_delai: bool = False
        self._job_delai: Optional[str] = None
        self._fermee: bool = False

        # Création de la fenêtre Tkinter
        self.root = tk.Tk()
        self.root.title(titre)
        self.root.configure(bg=self._COULEUR_FOND)
        self.root.resizable(False, False)
        self.root.protocol("WM_DELETE_WINDOW", self.ferme)

        self._signal = tk.IntVar(self.root, value=0)
        self._var_afficher_coups = tk.BooleanVar(self.root, value=afficher_coups)
        self._taille_case = max(52, min(72, 560 // self.taille))
        self._marge = 28

        self._construire_interface()
        self._redessiner()
        self._attendre_tour_programme()

    # ------------------------------------------------------------------
    # API publique de Partie
    # ------------------------------------------------------------------

    def exporte(self) -> Grille:
        """Renvoie une copie de la grille courante sous forme de liste de listes."""
        return _copier_grille(self._grille)

    def joueur_courant(self) -> int:
        """Renvoie le joueur dont c'est le tour : NOIR (1) ou BLANC (2)."""
        return self._joueur

    def est_terminee(self) -> bool:
        """Renvoie True si la partie est terminée ou si la fenêtre a été fermée."""
        return self._partie_terminee or self._fermee

    def joue(self, ligne: int, colonne: int) -> None:
        """Joue le coup (ligne, colonne) pour le joueur courant puis met à jour l'interface.

        Si le coup suivant appartient à un joueur humain, met l'exécution en attente
        du clic souris avant de rendre la main (au prochain tour non humain, ou à la
        fin de la partie).
        """
        if self._fermee:
            raise RuntimeError("La fenêtre de jeu est fermée.")
        if self._partie_terminee:
            raise RuntimeError("La partie est déjà terminée.")
        if not (isinstance(ligne, int) and isinstance(colonne, int)) or isinstance(ligne, bool) or isinstance(colonne, bool):
            raise ValueError(f"Coordonnées invalides : ({ligne!r}, {colonne!r}).")
        if not _pions_retournes(self._grille, self._joueur, ligne, colonne):
            msg = f"Coup illégal en ({ligne}, {colonne}) pour {self._nom_couleur(self._joueur)}."
            self._lbl_statut.config(text=msg)
            self._rafraichir_fenetre()
            raise ValueError(msg)

        joueur_prec = self._joueur
        self._executer_coup(
            ligne,
            colonne,
            info_extra=f"{self._nom_couleur(joueur_prec)} joue ({ligne}, {colonne})",
        )

        # Court délai visuel entre deux coups non humains (IA vs IA ou passage de tour)
        if not self._fermee and not self._partie_terminee and not self._est_humain(self._joueur) and self._delai > 0:
            self._demarrer_delai()

        self._attendre_tour_programme()

    def ferme(self) -> None:
        """Ferme proprement la fenêtre graphique."""
        if self._fermee:
            return
        self._fermee = True
        self._annuler_delai()
        self._reveiller()
        try:
            self.root.destroy()
        except tk.TclError:
            pass

    # ------------------------------------------------------------------
    # Construction de l'interface Tkinter
    # ------------------------------------------------------------------

    def _construire_interface(self) -> None:
        # Barre supérieure : scores et indicateur de trait
        cadre_haut = tk.Frame(self.root, bg=self._COULEUR_FOND, padx=12, pady=8)
        cadre_haut.pack(fill=tk.X)

        self._lbl_noir = tk.Label(
            cadre_haut,
            text="",
            font=("Helvetica", 12, "bold"),
            fg="#ffffff",
            bg="#2f363d",
            padx=12,
            pady=6,
            relief=tk.RIDGE,
            bd=2,
        )
        self._lbl_noir.pack(side=tk.LEFT, expand=True, fill=tk.X, padx=(0, 6))

        self._lbl_blanc = tk.Label(
            cadre_haut,
            text="",
            font=("Helvetica", 12, "bold"),
            fg="#111111",
            bg="#e6e6e6",
            padx=12,
            pady=6,
            relief=tk.RIDGE,
            bd=2,
        )
        self._lbl_blanc.pack(side=tk.RIGHT, expand=True, fill=tk.X, padx=(6, 0))

        # Plateau (Canvas)
        dim = self.taille * self._taille_case + 2 * self._marge
        self._canvas = tk.Canvas(
            self.root,
            width=dim,
            height=dim,
            bg=self._COULEUR_FOND,
            highlightthickness=0,
        )
        self._canvas.pack(padx=10, pady=2)
        self._canvas.bind("<Button-1>", self._clic_plateau)

        # Barre d'état
        self._lbl_statut = tk.Label(
            self.root,
            text="",
            font=("Helvetica", 11),
            fg="#f0f3f6",
            bg=self._COULEUR_FOND,
            pady=6,
        )
        self._lbl_statut.pack(fill=tk.X, padx=12)

        # Barre de boutons (unique et épurée)
        cadre_btn = tk.Frame(self.root, bg=self._COULEUR_FOND, padx=10)
        cadre_btn.pack(fill=tk.X, pady=(2, 10))

        tk.Button(
            cadre_btn, text="Nouvelle partie", command=self._btn_nouvelle_partie, width=14
        ).pack(side=tk.LEFT, padx=3)

        tk.Button(
            cadre_btn, text="Annuler", command=self._btn_annuler, width=9
        ).pack(side=tk.LEFT, padx=3)

        self._btn_pause = tk.Button(
            cadre_btn, text="Pause", command=self._btn_basculer_pause, width=9
        )
        self._btn_pause.pack(side=tk.LEFT, padx=3)

        tk.Button(
            cadre_btn, text="Quitter", command=self.ferme, width=8
        ).pack(side=tk.RIGHT, padx=3)

        tk.Checkbutton(
            cadre_btn,
            text="Coups valides",
            variable=self._var_afficher_coups,
            command=self._redessiner,
            bg=self._COULEUR_FOND,
            fg="#e0e0e0",
            selectcolor="#2f363d",
            activebackground=self._COULEUR_FOND,
            activeforeground="#ffffff",
        ).pack(side=tk.RIGHT, padx=6)

    # ------------------------------------------------------------------
    # Synchronisation événements Tkinter <-> script Python
    # ------------------------------------------------------------------

    def _est_humain(self, joueur: int) -> bool:
        return self._humains[joueur]

    def _nom_couleur(self, joueur: int) -> str:
        return "Noir" if joueur == NOIR else "Blanc"

    def _label_role(self, joueur: int) -> str:
        return "Humain" if self._est_humain(joueur) else "IA"

    def _reveiller(self) -> None:
        try:
            self._signal.set(self._signal.get() + 1)
        except tk.TclError:
            pass

    def _rafraichir_fenetre(self) -> None:
        if not self._fermee:
            try:
                self.root.update_idletasks()
                self.root.update()
            except tk.TclError:
                self._fermee = True

    def _annuler_delai(self) -> None:
        self._en_delai = False
        if self._job_delai is not None:
            try:
                self.root.after_cancel(self._job_delai)
            except tk.TclError:
                pass
            self._job_delai = None

    def _demarrer_delai(self) -> None:
        self._annuler_delai()
        self._en_delai = True
        try:
            self._job_delai = self.root.after(self._delai, self._fin_delai)
        except tk.TclError:
            self._en_delai = False
            self._fermee = True

    def _fin_delai(self) -> None:
        self._job_delai = None
        self._en_delai = False
        self._reveiller()

    def _doit_rendre_la_main(self) -> bool:
        if self._fermee:
            return True
        if self._en_pause or self._en_delai:
            return False
        if self._partie_terminee:
            return not self._attendre_fin
        return not self._est_humain(self._joueur)

    def _attendre_tour_programme(self) -> None:
        self._rafraichir_fenetre()
        while not self._doit_rendre_la_main():
            try:
                self.root.wait_variable(self._signal)
            except tk.TclError:
                self._fermee = True
                break

    # ------------------------------------------------------------------
    # Gestion des coups et des actions GUI
    # ------------------------------------------------------------------

    def _clic_plateau(self, event: tk.Event) -> None:
        if self._partie_terminee or not self._est_humain(self._joueur):
            return
        col = (event.x - self._marge) // self._taille_case
        lig = (event.y - self._marge) // self._taille_case
        if not (0 <= lig < self.taille and 0 <= col < self.taille):
            return
        if not _pions_retournes(self._grille, self._joueur, lig, col):
            self._lbl_statut.config(
                text=f"Coup illégal en ({lig}, {col}) pour {self._nom_couleur(self._joueur)}."
            )
            return
        self._executer_coup(lig, col)
        self._reveiller()

    def _executer_coup(self, lig: int, col: int, info_extra: str = "") -> None:
        self._historique.append((_copier_grille(self._grille), self._joueur, self._dernier_coup))
        joueur_qui_joue = self._joueur
        _appliquer_coup(self._grille, joueur_qui_joue, lig, col)
        self._dernier_coup = (lig, col)

        suivant = _adversaire(joueur_qui_joue)
        coups_suiv = _coups_legaux(self._grille, suivant)
        coups_meme = _coups_legaux(self._grille, joueur_qui_joue)

        message_passe = ""
        if coups_suiv:
            self._joueur = suivant
        elif coups_meme:
            self._joueur = joueur_qui_joue
            message_passe = f" — {self._nom_couleur(suivant)} passe son tour !"
        else:
            self._partie_terminee = True

        self._redessiner(info_extra=info_extra, message_passe=message_passe)

    def _btn_nouvelle_partie(self) -> None:
        self._annuler_delai()
        self._grille = _copier_grille(self._grille_depart)
        self._joueur = NOIR
        self._historique.clear()
        self._dernier_coup = None
        self._partie_terminee = False
        self._en_pause = False
        self._btn_pause.config(text="Pause")
        self._redessiner()
        self._reveiller()

    def _btn_annuler(self) -> None:
        if not self._historique:
            return
        self._annuler_delai()
        self._partie_terminee = False

        un_seul_humain = self._est_humain(NOIR) != self._est_humain(BLANC)
        grille, joueur, dernier = self._historique.pop()
        if un_seul_humain:
            while not self._est_humain(joueur) and self._historique:
                grille, joueur, dernier = self._historique.pop()

        self._grille = grille
        self._joueur = joueur
        self._dernier_coup = dernier
        if not self._est_humain(self._joueur):
            self._en_pause = True
            self._btn_pause.config(text="Reprendre")
        self._redessiner(info_extra="Coup annulé")
        self._reveiller()

    def _btn_basculer_pause(self) -> None:
        self._en_pause = not self._en_pause
        self._btn_pause.config(text="Reprendre" if self._en_pause else "Pause")
        if self._en_pause:
            self._annuler_delai()
            self._lbl_statut.config(text="Partie en pause.")
        else:
            self._redessiner()
            self._reveiller()

    # ------------------------------------------------------------------
    # Dessin du plateau et mise à jour des labels
    # ------------------------------------------------------------------

    def _redessiner(self, info_extra: str = "", message_passe: str = "") -> None:
        if self._fermee:
            return
        self._canvas.delete("all")
        tc = self._taille_case
        m = self._marge
        n = self.taille

        # Coordonnées 0..n-1 (indices Python ligne/colonne)
        for idx in range(n):
            cx = m + idx * tc + tc / 2
            cy = m + idx * tc + tc / 2
            self._canvas.create_text(cx, m / 2, text=str(idx), fill="#b8c4cc", font=("Helvetica", 10, "bold"))
            self._canvas.create_text(m / 2, cy, text=str(idx), fill="#b8c4cc", font=("Helvetica", 10, "bold"))

        # Cases et pions
        for i in range(n):
            for j in range(n):
                x0, y0 = m + j * tc, m + i * tc
                x1, y1 = x0 + tc, y0 + tc
                fond = self._COULEUR_PLATEAU if (i + j) % 2 == 0 else self._COULEUR_CASE_ALT
                self._canvas.create_rectangle(
                    x0, y0, x1, y1, fill=fond, outline=self._COULEUR_GRILLE, width=1.5
                )

                val = self._grille[i][j]
                if val != VIDE:
                    pad = tc * 0.12
                    if val == NOIR:
                        self._canvas.create_oval(
                            x0 + pad, y0 + pad, x1 - pad, y1 - pad,
                            fill=self._COULEUR_NOIR, outline="#000000", width=2,
                        )
                        self._canvas.create_arc(
                            x0 + pad + 4, y0 + pad + 4, x1 - pad - 4, y1 - pad - 4,
                            start=45, extent=90, style=tk.ARC,
                            outline=self._COULEUR_NOIR_REFLET, width=2,
                        )
                    else:
                        self._canvas.create_oval(
                            x0 + pad, y0 + pad, x1 - pad, y1 - pad,
                            fill=self._COULEUR_BLANC, outline=self._COULEUR_BLANC_BORD, width=2,
                        )

                    if self._dernier_coup == (i, j):
                        r = tc * 0.11
                        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
                        self._canvas.create_oval(
                            cx - r, cy - r, cx + r, cy + r,
                            fill=self._COULEUR_DERNIER_COUP, outline="",
                        )

        # Marqueurs de coups légaux
        if not self._partie_terminee and self._var_afficher_coups.get():
            for i, j in _coups_legaux(self._grille, self._joueur):
                cx = m + j * tc + tc / 2
                cy = m + i * tc + tc / 2
                r = tc * 0.13
                self._canvas.create_oval(
                    cx - r, cy - r, cx + r, cy + r,
                    fill=self._COULEUR_COUP_LEGAL, outline=self._COULEUR_GRILLE, width=1,
                )

        # Scores et indicateur de trait
        nb_n, nb_b = _compter_pions(self._grille)
        fleche_n = "▶ " if (not self._partie_terminee and self._joueur == NOIR) else ""
        fleche_b = "▶ " if (not self._partie_terminee and self._joueur == BLANC) else ""
        self._lbl_noir.config(
            text=f"{fleche_n}● Noir ({self._label_role(NOIR)}) : {nb_n}",
            bd=3 if (not self._partie_terminee and self._joueur == NOIR) else 1,
        )
        self._lbl_blanc.config(
            text=f"{fleche_b}○ Blanc ({self._label_role(BLANC)}) : {nb_b}",
            bd=3 if (not self._partie_terminee and self._joueur == BLANC) else 1,
        )

        # Statut
        if self._partie_terminee:
            if nb_n > nb_b:
                gagnant = f"Victoire de Noir ({nb_n} à {nb_b}) !"
            elif nb_b > nb_n:
                gagnant = f"Victoire de Blanc ({nb_b} à {nb_n}) !"
            else:
                gagnant = f"Match nul ({nb_n} à {nb_b}) !"
            self._lbl_statut.config(text=f"Partie terminée — {gagnant}")
        else:
            tour = f"Au tour de {self._nom_couleur(self._joueur)}"
            if not self._est_humain(self._joueur):
                tour += " (en attente de partie.joue)"
            if info_extra:
                self._lbl_statut.config(text=f"{info_extra}{message_passe} | {tour}")
            else:
                self._lbl_statut.config(text=f"{tour}{message_passe}")

        self._rafraichir_fenetre()


def cree_partie(
    taille: int = 8,
    humain_noir: bool = True,
    humain_blanc: bool = True,
    delai: int = 300,
    afficher_coups: bool = True,
    titre: str = "Othello",
    attendre_fin: bool = True,
) -> Partie:
    """Crée et affiche une partie d'Othello dans une fenêtre Tkinter.

    Paramètres :
        taille         : taille du plateau (entier pair >= 4, par défaut 8).
        humain_noir    : True si Noir joue à la souris, False si piloté par ``partie.joue``.
        humain_blanc   : True si Blanc joue à la souris, False si piloté par ``partie.joue``.
        delai          : délai en ms entre deux coups non humains (par défaut 300).
        afficher_coups : affiche des pastilles sur les coups valides (par défaut True).
        titre          : titre de la fenêtre.
        attendre_fin   : si True (défaut), laisse la fenêtre ouverte en fin de partie jusqu'à fermeture.

    Renvoie :
        Un objet ``Partie`` permettant d'appeler ``exporte()``, ``joue(ligne, colonne)``,
        ``joueur_courant()``, ``est_terminee()`` et ``ferme()``.
    """
    return Partie(
        taille=taille,
        humain_noir=humain_noir,
        humain_blanc=humain_blanc,
        delai=delai,
        afficher_coups=afficher_coups,
        titre=titre,
        attendre_fin=attendre_fin,
    )


if __name__ == "__main__":
    cree_partie(taille=8, humain_noir=True, humain_blanc=True)
