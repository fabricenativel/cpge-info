#!/usr/bin/env python3
import argparse
import os
import re
import shutil
import statistics
import subprocess
import sys
import tempfile
from dataclasses import dataclass
from datetime import date, datetime
from typing import Dict, List, Optional, Tuple

import ezodf as ods
from colorama import Fore, Style

# Constantes de structure du fichier Calc
DS_DATE = (0, 0)         # Emplacement de la date du DS
DS_TITRE = (0, 1)        # Emplacement du titre du DS
COL_EXO_START = 1
LIG_EXO = 1
LIG_ELEVE_START = 5
COL_ELEVE_START = 0
DS_PREFIX = "DS"

# Styles d'affichage console
CTITLE = Fore.RED + chr(0x25CF) + Fore.LIGHTCYAN_EX
TTITLE = Fore.LIGHTYELLOW_EX
BULLET = chr(0x2022)

ENTETE = r'''\documentclass[11pt,a4paper]{article}
\usepackage{Act}
\begin{document}
\input{\detokenize{/home/fenarius/Travail/Cours/cpge-info/latex/Macros.tex}}
'''

TOP = r'''
\begin{tcolorbox}[enhanced,width=\textwidth,center upper,fontupper=\bfseries,drop shadow southwest,sharp corners]
!!NOM!!
\end{tcolorbox}
\medskip
\begin{tabularx}{\textwidth}{p{5cm}X}
	\alertbox{\faAward}{Note}{
		\begin{itemize}[leftmargin=0pt]
			\item[\textbullet] Note : \textbf{\large !!NOTE!!}
			\item[\textbullet] Rang : \textbf{!!RANG!!}
			\item[\textbullet] Traité : !!TRAITE!! \%
		\end{itemize}
	} &
	\alertbox{\faChartLine}{Statistiques des notes}{
		\psset{xunit=1cm, yunit=1cm,fillstyle=solid}
		\begin{pspicture}(0,-0.1)(16,1.45)
			\savedata{\data}[!!SERIE!!]
			\rput{-90}(0,0.9){\psBoxplot[barwidth=1.1cm,yunit=0.5,fillcolor=gray,linewidth=1pt]{\data}}
			\psaxes[yAxis=false,dx=1cm,Dx=2,labelsep=1pt,linecolor=gray,xlabelFontSize=\scriptstyle](0,0)(10.1,4)
			!!DOT_ELEVE!!
			\psdot[dotsize=6pt,dotstyle=x,linecolor=black,linewidth=3pt](!!MOYENNE_POS!!,0.85)
		\end{pspicture}
	} \\
\end{tabularx}\\
\begin{tabularx}{\textwidth}{X}
\alertbox{\faComment}{Commentaire}
{
	!!APPRECIATION!!
}
\end{tabularx} \vspace{0.1cm} \\
'''

BOTTOM = r'''
\vspace{0.25cm}
\noindent\ding{113} \textbf{\sffamily{Historique des notes}} \smallskip \\
\begin{tabular}{@{}m{10.5cm}@{\quad}m{5.2cm}@{}}
\psset{xunit=1.4cm, yunit=0.17cm}
\begin{pspicture}(-0.7,-2.6)(!!XMAX_PAD!!,21.5)
% Grille horizontale légère
!!GRID_LINES!!
% Bande grisée min-max
\pspolygon[linestyle=none,fillstyle=solid,fillcolor=gray!20]!!BAND_POLYGON!!
% Axes
\psaxes[
	Dx=1,
	Dy=4,
	Ox=0,
	Oy=0,
	labels=y,
	ticks=all,
	xlabelFontSize=\scriptstyle,
	ylabelFontSize=\scriptstyle,
	linecolor=black!75
](0,0)(0,0)(!!XMAX!!,20)
!!XLABELS!!
% Minimum de la classe
\listplot[plotstyle=line,showpoints=true,linecolor=darkgray,linewidth=0.85pt,dotstyle=*,dotsize=2.5pt]{%
!!MIN!!
}
% Maximum de la classe
\listplot[plotstyle=line,showpoints=true,linecolor=darkgray,linewidth=0.85pt,dotstyle=*,dotsize=2.5pt]{%
!!MAX!!
}
% Moyenne de la classe
\listplot[plotstyle=line,showpoints=true,linecolor=darkgray,linewidth=1.3pt,dotstyle=x,dotsize=5.5pt,linestyle=dashed,dash=4pt 2.5pt]{%
!!MOY!!
}
!!PLOT_ELEVE!!
!!LABELS_ELEVE!!
\end{pspicture}
&
\fbox{\parbox{4.7cm}{\footnotesize
	\textbf{Légende}\\[4pt]
	\psset{xunit=1cm,yunit=1cm}
	\begin{pspicture}(0,-0.08)(0.75,0.22)
		\psline[linecolor=black,linewidth=1.8pt](0,0.08)(0.7,0.08)
		\psdot[dotstyle=diamond*,dotsize=5.5pt,linecolor=black](0.35,0.08)
	\end{pspicture} \; Note de l'élève\\[4pt]
	\begin{pspicture}(0,-0.08)(0.75,0.22)
		\psline[linecolor=darkgray,linewidth=1.3pt,linestyle=dashed,dash=3pt 2pt](0,0.08)(0.7,0.08)
		\psdot[dotstyle=x,dotsize=5pt,linecolor=darkgray](0.35,0.08)
	\end{pspicture} \; Moyenne de la classe\\[4pt]
	\begin{pspicture}(0,-0.08)(0.75,0.22)
		\psframe[fillstyle=solid,fillcolor=gray!20,linecolor=darkgray,linewidth=0.7pt](0,-0.02)(0.7,0.18)
	\end{pspicture} \; Étendue (min -- max)
}}
\end{tabular}
'''

FIN = r'''\end{document}
'''


@dataclass
class StatDS:
    minimum: float
    maximum: float
    moyenne: float
    mediane: float
    ecart_type: float
    effectif: int


@dataclass
class Eleve:
    cle: str
    nom: str
    prenom: str
    pts_exo: Tuple[Tuple[object, ...], ...]
    note: Optional[float]
    appreciation: str
    rang: Optional[int] = None


def ptitle(t: str) -> None:
    print(f"{CTITLE} {t}{Style.RESET_ALL}")


def pwarn(msg: str) -> None:
    print(f"{Fore.YELLOW}  [Attention] {msg}{Style.RESET_ALL}")


def get_default_ods_file() -> str:
    """Détermine le fichier NotesAAAA.ods selon l'année scolaire courante (rentrée en août/septembre)."""
    today = date.today()
    annee_scolaire = today.year - 1 if today.month <= 7 else today.year
    return f"Notes{annee_scolaire}.ods"


def escape_latex(text: str) -> str:
    """Échappe les caractères spéciaux LaTeX dans un texte libre (appréciation, thème, nom)."""
    if not text:
        return ""
    replacements = {
        "\\": r"\textbackslash{}",
        "&": r"\&",
        "%": r"\%",
        "$": r"\$",
        "#": r"\#",
        "_": r"\_",
        "{": r"\{",
        "}": r"\}",
        "~": r"\textasciitilde{}",
        "^": r"\textasciicircum{}",
    }
    return "".join(replacements.get(ch, ch) for ch in text)


def format_date_fr(raw_date: object) -> str:
    """Convertit une date ISO (YYYY-MM-DD) en format français (DD/MM/YYYY)."""
    if raw_date is None:
        return ""
    s = str(raw_date).strip()
    try:
        dt = datetime.strptime(s, "%Y-%m-%d")
        return dt.strftime("%d/%m/%Y")
    except ValueError:
        return s


def normalize_name(raw: str) -> str:
    return " ".join(raw.strip().split())


def parse_nom_prenom(raw: str) -> Tuple[str, str]:
    """Sépare NOM(S) en majuscules et Prénom(s) à partir d'une chaîne normalisée."""
    cleaned = normalize_name(raw)
    tokens = cleaned.split(" ")
    nom_tokens: List[str] = []
    prenom_tokens: List[str] = []
    in_prenom = False
    for tok in tokens:
        # Un mot contenant au moins une minuscule marque le début du prénom
        if not in_prenom and any(c.islower() for c in tok):
            in_prenom = True
        if in_prenom:
            prenom_tokens.append(tok)
        else:
            nom_tokens.append(tok)
    if not nom_tokens:
        return cleaned, ""
    return " ".join(nom_tokens), " ".join(prenom_tokens)


def is_number(val: object) -> bool:
    return isinstance(val, (int, float)) and not isinstance(val, bool)


def get_ds_numbers(data) -> List[int]:
    """Retourne la liste triée des numéros d'onglets nommés DS<n>."""
    nums = []
    for sheet in data.sheets:
        m = re.fullmatch(rf"{DS_PREFIX}(\d+)", sheet.name)
        if m:
            nums.append(int(m.group(1)))
    return sorted(nums)


def get_infods(data, nds: int) -> Tuple[object, str]:
    sheet_ds = data.sheets[f"{DS_PREFIX}{nds}"]
    dds = sheet_ds[DS_DATE].value
    tds = sheet_ds[DS_TITRE].value or ""
    return dds, str(tds)


def get_exos(data, nds: int) -> Tuple[Tuple[Tuple[int, ...], ...], Tuple[Tuple[str, ...], ...]]:
    """Renvoie (coefficients_par_exo, themes_par_exo) pour l'onglet DS<nds>."""
    sheet_ds = data.sheets[f"{DS_PREFIX}{nds}"]
    col_exo = COL_EXO_START
    ncols = sheet_ds.ncols()
    exos = []
    all_themes = []
    while col_exo < ncols and sheet_ds[LIG_EXO, col_exo].value != "Note":
        cell = sheet_ds[LIG_EXO, col_exo]
        nb_questions = cell.span[1]
        coeff = [int(sheet_ds[LIG_EXO + 2, col_exo + i].value) for i in range(nb_questions)]
        themes = [str(sheet_ds[LIG_EXO + 3, col_exo + i].value or "") for i in range(nb_questions)]
        col_exo += nb_questions
        exos.append(tuple(coeff))
        all_themes.append(tuple(themes))
    return tuple(exos), tuple(all_themes)


def get_eleves(data, nds: int, lexos: Tuple[Tuple[int, ...], ...], warn: bool = True) -> List[Eleve]:
    """Lit proprement tous les élèves de l'onglet DS<nds>."""
    sheet_ds = data.sheets[f"{DS_PREFIX}{nds}"]
    lst_eleves: List[Eleve] = []
    for lig in range(LIG_ELEVE_START, sheet_ds.nrows()):
        raw_nom = sheet_ds[lig, COL_ELEVE_START].value
        if raw_nom is None or str(raw_nom).strip() == "":
            break
        cle = normalize_name(str(raw_nom))
        nom, prenom = parse_nom_prenom(cle)

        pts = []
        col = COL_ELEVE_START + 1
        nb_none_q = 0
        for exo in lexos:
            pts_exo = []
            for p in range(len(exo)):
                val = sheet_ds[lig, col + p].value
                if val is None:
                    nb_none_q += 1
                pts_exo.append(val)
            pts.append(tuple(pts_exo))
            col += len(exo)

        raw_note = sheet_ds[lig, col].value
        note = float(raw_note) if is_number(raw_note) else None

        raw_app = sheet_ds[lig, col + 1].value if col + 1 < sheet_ds.ncols() else None
        appreciation = str(raw_app).strip() if raw_app is not None else ""

        if warn:
            if note is None:
                pwarn(f"DS{nds} — {cle} : note absente ou non numérique ({raw_note!r}).")
            elif nb_none_q > 0:
                pwarn(f"DS{nds} — {cle} : {nb_none_q} cellule(s) de question vide(s) (traitées comme NT).")
            if not appreciation:
                pwarn(f"DS{nds} — {cle} : appréciation vide.")

        lst_eleves.append(Eleve(cle=cle, nom=nom, prenom=prenom, pts_exo=tuple(pts), note=note, appreciation=appreciation))
    return lst_eleves


def compute_stats(eleves: List[Eleve]) -> StatDS:
    notes_valides = [e.note for e in eleves if e.note is not None]
    if not notes_valides:
        return StatDS(0.0, 0.0, 0.0, 0.0, 0.0, 0)
    ecart = statistics.pstdev(notes_valides) if len(notes_valides) > 1 else 0.0
    return StatDS(
        minimum=min(notes_valides),
        maximum=max(notes_valides),
        moyenne=statistics.mean(notes_valides),
        mediane=statistics.median(notes_valides),
        ecart_type=ecart,
        effectif=len(notes_valides),
    )


def assign_ranks(eleves: List[Eleve]) -> List[float]:
    """Calcule et attribue les rangs (avec gestion des ex-aequo) et renvoie la série triée décroissante."""
    notes_valides = sorted((e.note for e in eleves if e.note is not None), reverse=True)
    for e in eleves:
        if e.note is not None:
            e.rang = notes_valides.index(e.note) + 1
        else:
            e.rang = None
    return notes_valides


def load_history(data, ds_nums: List[int]) -> Tuple[Dict[int, StatDS], Dict[str, List[Tuple[int, float]]]]:
    """Charge en une seule passe les statistiques et l'historique des notes pour les DS donnés."""
    stats_par_ds: Dict[int, StatDS] = {}
    historique: Dict[str, List[Tuple[int, float]]] = {}
    for num in ds_nums:
        lexos, _ = get_exos(data, num)
        eleves_ds = get_eleves(data, num, lexos, warn=False)
        stats_par_ds[num] = compute_stats(eleves_ds)
        for e in eleves_ds:
            if e.note is not None:
                historique.setdefault(e.cle, []).append((num, e.note))
    return stats_par_ds, historique


def question(prompt: str, valid_values: List[int]) -> int:
    if len(valid_values) == 1:
        return valid_values[0]
    vmin, vmax = min(valid_values), max(valid_values)
    while True:
        raw = input(f"{prompt} ({vmin} ... {vmax}) : ").strip()
        try:
            r = int(raw)
            if r in valid_values:
                return r
        except ValueError:
            pass
        print(f"Veuillez saisir un entier parmi {valid_values}.")


def pdisplay(p: int, t: int, z: int) -> str:
    pct = round(p / t * 100) if t > 0 else 0
    return rf"{pct}\% \;{{\small ({str(p).zfill(z)}/{t})}}"


def format_nom(nom: str, prenom: str) -> str:
    return rf"{{\sc {{\large {escape_latex(nom)}}}}} {escape_latex(prenom)}"


def make_tex_eleve(
    eleve: Eleve,
    ds_num: int,
    serie_notes: List[float],
    lexos: Tuple[Tuple[int, ...], ...],
    lthemes: Tuple[Tuple[str, ...], ...],
    stats_par_ds: Dict[int, StatDS],
    historique: Dict[str, List[Tuple[int, float]]],
) -> str:
    stat_courant = stats_par_ds[ds_num]

    nbquestions = sum(len(ex) for ex in eleve.pts_exo)
    nbtraites = sum(1 for ex in eleve.pts_exo for q in ex if is_number(q))
    traite = round(nbtraites / nbquestions * 100) if nbquestions > 0 else 0

    str_serie = " ".join(f"{n:.1f}" for n in serie_notes)
    if eleve.note is not None:
        note_str = f"{eleve.note:.1f}"
        rang_str = f"{eleve.rang} / {stat_courant.effectif}"
        dot_eleve = (
            rf"\psdot[dotsize=8pt,dotstyle=diamond,linecolor=black,"
            rf"fillstyle=solid,fillcolor=white,linewidth=1pt]({eleve.note / 2:.4f},0.85)"
        )
    else:
        note_str = "Abs."
        rang_str = "--"
        dot_eleve = ""

    top = TOP.replace("!!NOM!!", format_nom(eleve.nom, eleve.prenom))
    top = top.replace("!!NOTE!!", note_str)
    top = top.replace("!!RANG!!", rang_str)
    top = top.replace("!!TRAITE!!", str(traite))
    top = top.replace("!!SERIE!!", str_serie)
    top = top.replace("!!DOT_ELEVE!!", dot_eleve)
    top = top.replace("!!MOYENNE_POS!!", f"{stat_courant.moyenne / 2:.4f}")
    top = top.replace("!!APPRECIATION!!", escape_latex(eleve.appreciation) or r"\textit{Aucun commentaire.}")

    # Tableau des résultats par thème (en conservant l'ordre d'apparition)
    lst_themes: List[str] = []
    for ex in lthemes:
        for th in ex:
            if th not in lst_themes:
                lst_themes.append(th)

    pts_total_th = {t: 0 for t in lst_themes}
    pts_eleve_th = {t: 0 for t in lst_themes}
    nb_total_th = {t: 0 for t in lst_themes}
    traite_eleve_th = {t: 0 for t in lst_themes}

    for ind_ex, exo_coeffs in enumerate(lexos):
        for ind_qu, coeff in enumerate(exo_coeffs):
            th = lthemes[ind_ex][ind_qu]
            pts_total_th[th] += 5 * coeff
            nb_total_th[th] += 1
            val = eleve.pts_exo[ind_ex][ind_qu]
            if is_number(val):
                pts_eleve_th[th] += int(round(val * coeff))
                traite_eleve_th[th] += 1

    theme_part = r'''\medskip
\noindent\ding{113} \textbf{\sffamily{Résultats par thème}} \smallskip \\
\renewcommand{\arraystretch}{1.15}
\begin{tabular}{|l|r|r|}
\cline{2-3}
\multicolumn{1}{l|}{} & \multicolumn{1}{|c|}{Points} & \multicolumn{1}{|c|}{Traitées} \\
\hline
'''
    for th in lst_themes:
        theme_part += (
            f"{{{escape_latex(th)}}} & {pdisplay(pts_eleve_th[th], pts_total_th[th], 2)} "
            f"& {pdisplay(traite_eleve_th[th], nb_total_th[th], 1)} \\\\ \\hline\n"
        )
    theme_part += r"\end{tabular}\par" + "\n"

    # Tableau des résultats par exercice
    exo_part = r'''\vspace{0.35cm}
\noindent\ding{113} \textbf{\sffamily{Résultats par exercice}} \smallskip \\
\renewcommand{\arraystretch}{1.15}
\begin{tabular}{|l|r|r|}
\cline{2-3}
\multicolumn{1}{l|}{} & \multicolumn{1}{|c|}{Points} & \multicolumn{1}{|c|}{Traitées} \\
\hline
'''
    for ind_ex, exo_coeffs in enumerate(lexos):
        pts_total = 5 * sum(exo_coeffs)
        pts_eleve = 0
        total = len(exo_coeffs)
        nb_tr = 0
        for ind_qu, coeff in enumerate(exo_coeffs):
            val = eleve.pts_exo[ind_ex][ind_qu]
            if is_number(val):
                pts_eleve += int(round(coeff * val))
                nb_tr += 1
        exo_part += (
            f"Exercice {{{ind_ex + 1}}} & {pdisplay(pts_eleve, pts_total, 2)} "
            f"& {pdisplay(nb_tr, total, 1)} \\\\ \\hline\n"
        )
    exo_part += r"\end{tabular}\par" + "\n"

    # Graphique d'historique (uniquement pertinent à partir de 2 DS)
    ds_jusqua_courant = sorted(num for num in stats_par_ds if num <= ds_num)
    bottom = ""
    if len(ds_jusqua_courant) >= 2:
        xmax = max(6, max(ds_jusqua_courant) + 1)
        grid_lines = "\n".join(
            rf"\psline[linecolor=gray!35,linewidth=0.4pt](0,{y})({xmax},{y})"
            for y in (4, 8, 12, 16, 20)
        )
        xlabels = "\n".join(
            rf"\uput[d]({k},0){{\scriptsize DS {k}}}"
            for k in range(1, xmax + 1)
        )
        poly_min = "".join(f"({num},{stats_par_ds[num].minimum:.2f})" for num in ds_jusqua_courant)
        poly_max = "".join(f"({num},{stats_par_ds[num].maximum:.2f})" for num in reversed(ds_jusqua_courant))
        band_polygon = poly_min + poly_max

        all_notes_el = [(n, v) for (n, v) in historique.get(eleve.cle, []) if n <= ds_num]
        if all_notes_el:
            mnotes = "\n".join(f"{num} {val:.2f}" for num, val in all_notes_el)
            plot_eleve = (
                r"\listplot[plotstyle=line,showpoints=true,linecolor=black,linewidth=1.8pt,"
                r"dotstyle=diamond*,dotsize=6pt]{%" + "\n" + mnotes + "\n}"
            )
            labels_list = []
            for num, val in all_notes_el:
                st_ds = stats_par_ds[num]
                # Place l'étiquette du côté le plus dégagé (loin des bords min/max/moyenne)
                if st_ds.maximum - val < 2.2 or val > 17.5:
                    pos = "d"
                elif val - st_ds.minimum < 2.2 or val < 2.5:
                    pos = "u"
                elif val >= st_ds.moyenne:
                    pos = "u"
                else:
                    pos = "d"
                labels_list.append(
                    rf"\uput{{5pt}}[{pos}]({num},{val:.2f})"
                    rf"{{\psframebox*[framesep=0.8pt,fillcolor=white]{{\scriptsize\textbf{{{val:.1f}}}}}}}"
                )
            labels_eleve = "\n".join(labels_list)
        else:
            plot_eleve = ""
            labels_eleve = ""

        mmoy = "\n".join(f"{num} {stats_par_ds[num].moyenne:.2f}" for num in ds_jusqua_courant)
        mmin = "\n".join(f"{num} {stats_par_ds[num].minimum:.2f}" for num in ds_jusqua_courant)
        mmax = "\n".join(f"{num} {stats_par_ds[num].maximum:.2f}" for num in ds_jusqua_courant)

        bottom = BOTTOM.replace("!!XMAX_PAD!!", f"{xmax + 0.4:.1f}")
        bottom = bottom.replace("!!XMAX!!", str(xmax))
        bottom = bottom.replace("!!GRID_LINES!!", grid_lines)
        bottom = bottom.replace("!!XLABELS!!", xlabels)
        bottom = bottom.replace("!!BAND_POLYGON!!", band_polygon)
        bottom = bottom.replace("!!PLOT_ELEVE!!", plot_eleve)
        bottom = bottom.replace("!!LABELS_ELEVE!!", labels_eleve)
        bottom = bottom.replace("!!MOY!!", mmoy)
        bottom = bottom.replace("!!MIN!!", mmin)
        bottom = bottom.replace("!!MAX!!", mmax)

    return top + theme_part + exo_part + bottom


def make_tex(
    ds_num: int,
    dateds: str,
    eleves: List[Eleve],
    serie_notes: List[float],
    lexos: Tuple[Tuple[int, ...], ...],
    lthemes: Tuple[Tuple[str, ...], ...],
    stats_par_ds: Dict[int, StatDS],
    historique: Dict[str, List[Tuple[int, float]]],
) -> str:
    tex_filename = f"{DS_PREFIX}{ds_num}-Resultats.tex"
    fiches = [
        make_tex_eleve(e, ds_num, serie_notes, lexos, lthemes, stats_par_ds, historique)
        for e in eleves
    ]
    with open(tex_filename, "w", encoding="utf-8") as writer:
        writer.write(ENTETE)
        writer.write(rf"\RDS{{{ds_num}}}{{{dateds}}}" + "\n")
        writer.write("\n\\pagebreak\n".join(fiches))
        writer.write("\n" + FIN)
    return tex_filename


def compile_tex_to_pdf(tex_filename: str) -> bool:
    """Compile le fichier .tex via latex -> dvips -> ps2pdf (PSTricks) dans un dossier isolé."""
    base = os.path.splitext(os.path.basename(tex_filename))[0]
    abs_tex = os.path.abspath(tex_filename)
    target_pdf = os.path.join(os.path.dirname(abs_tex), f"{base}.pdf")
    with tempfile.TemporaryDirectory() as tmpdir:
        tmp_tex = os.path.join(tmpdir, f"{base}.tex")
        shutil.copy2(abs_tex, tmp_tex)
        cmds = [
            ["latex", "-interaction=nonstopmode", "-shell-escape", f"{base}.tex"],
            ["dvips", "-q", f"{base}.dvi", "-o", f"{base}.ps"],
            ["ps2pdf", "-dALLOWPSTRANSPARENCY", f"{base}.ps", f"{base}.pdf"],
        ]
        for cmd in cmds:
            res = subprocess.run(cmd, cwd=tmpdir, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
            if res.returncode != 0:
                print(f"{Fore.RED}Erreur lors de {' '.join(cmd)} :{Style.RESET_ALL}")
                print(res.stdout[-800:] if res.stdout else res.stderr[-800:])
                return False
        shutil.copy2(os.path.join(tmpdir, f"{base}.pdf"), target_pdf)
    return True


def main() -> int:
    parser = argparse.ArgumentParser(description="Génère les fiches de résultats LaTeX/PDF des DS.")
    parser.add_argument("-f", "--file", default=get_default_ods_file(), help="Fichier Calc (.ods)")
    parser.add_argument("--ds", type=int, default=None, help="Numéro du DS à traiter")
    parser.add_argument("-c", "--compile", action="store_true", help="Compile automatiquement le .tex en PDF")
    args = parser.parse_args()

    if not os.path.isfile(args.file):
        print(f"Le fichier de notes ({args.file}) est absent !")
        return 1

    data = ods.opendoc(args.file)
    ds_nums = get_ds_numbers(data)
    if not ds_nums:
        print(f"Aucun onglet DS trouvé dans {args.file} !")
        return 1

    ptitle(f"{len(ds_nums)} DS trouvé(s) dans {args.file} :")
    for num in ds_nums:
        raw_date, titre_ds = get_infods(data, num)
        print(f"  {TTITLE}{BULLET} DS{num} (le {format_date_fr(raw_date)}) : {titre_ds}{Style.RESET_ALL}")

    if args.ds is not None:
        if args.ds not in ds_nums:
            print(f"Le DS{args.ds} n'existe pas (disponibles : {ds_nums}).")
            return 1
        rep = args.ds
    else:
        rep = question("Entrez le numéro de DS", ds_nums)

    raw_date, _ = get_infods(data, rep)
    date_fr = format_date_fr(raw_date)

    ptitle(f"Liste des exercices du DS{rep}")
    lexos, lthemes = get_exos(data, rep)
    for iex, ex in enumerate(lexos):
        print(f"\t{TTITLE}{BULLET} Exercice {iex + 1} : {Style.RESET_ALL}{len(ex)} questions -- {sum(ex) * 5} points : {ex}")

    eleves = get_eleves(data, rep, lexos, warn=True)
    serie_notes = assign_ranks(eleves)

    # Historique jusqu'au DS courant uniquement
    ds_historique = [num for num in ds_nums if num <= rep]
    stats_par_ds, historique = load_history(data, ds_historique)
    st = stats_par_ds[rep]

    ptitle(f"Statistiques du DS{rep} ({st.effectif} copies notées sur {len(eleves)} élèves)")
    print(
        f"  Moyenne : {st.moyenne:.2f} | Médiane : {st.mediane:.2f} | "
        f"Écart-type : {st.ecart_type:.2f} | Min : {st.minimum:.1f} | Max : {st.maximum:.1f}"
    )

    tex_file = make_tex(rep, date_fr, eleves, serie_notes, lexos, lthemes, stats_par_ds, historique)
    print(f"Fichier LaTeX généré : {tex_file}")

    if args.compile:
        ptitle(f"Compilation PDF de {tex_file}...")
        if compile_tex_to_pdf(tex_file):
            print(f"{Fore.GREEN}PDF généré : {os.path.splitext(tex_file)[0]}.pdf{Style.RESET_ALL}")
        else:
            return 1

    return 0


if __name__ == "__main__":
    sys.exit(main())
