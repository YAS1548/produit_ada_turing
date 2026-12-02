import tkinter as tk                       # importe Tkinter, la bibliothèque pour créer des fenêtres
from tkinter import ttk                    # importe les widgets "modernes" (onglets, tableau)
from fractions import Fraction             # importe les fractions exactes (1/6, -1/30...) sans arrondi

PAPIER = "#F4ECD8"                         # couleur de fond (parchemin), comme dans le rapport
BORDEAUX = "#7A1F2B"                       # couleur d'Ada
BLEU = "#1F3A4D"                           # couleur de Turing
OR = "#B08D3C"                             # couleur des filets


def calculer(N):                           # calcule les nombres de Bernoulli façon Note G jusqu'à n = N
    B = {}                                 # dictionnaire qui garde B1, B3, B5... déjà trouvés
    etapes = []                            # liste des étapes du dernier calcul
    for n in range(1, N + 1):              # on calcule B1, puis B3, puis B5... jusqu'à B(2N-1)
        etapes = []                        # on repart d'une liste vide pour ce n
        A0 = Fraction(-(2 * n - 1), 2 * (2 * n + 1))           # A0 = -1/2 * (2n-1)/(2n+1)
        etapes.append(("A0 = -1/2 · (2n-1)/(2n+1)", A0))       # on mémorise cette étape
        somme = A0                         # la somme commence avec A0
        A = None                           # A sera A1, puis A3, puis A5... (pas encore défini)
        for k in range(1, n):              # k va de 1 à n-1 (une fois par nombre déjà connu)
            if k == 1:                     # pour le premier terme...
                A = Fraction(n)            # ...A1 = 2n/2, donc simplement n
            else:                          # pour les termes suivants...
                A = A * Fraction((2 * n - 2 * k + 3) * (2 * n - 2 * k + 2), (2 * k - 1) * (2 * k))  # on multiplie par le facteur suivant
            terme = A * B[2 * k - 1]       # on multiplie A(2k-1) par B(2k-1) déjà calculé
            etapes.append((f"A{2 * k - 1} = {A}", A))          # on mémorise la valeur de A
            etapes.append((f"A{2 * k - 1} · B{2 * k - 1}", terme))  # on mémorise le produit
            somme = somme + terme          # on ajoute ce produit à la somme
        etapes.append(("Somme A0 + A1·B1 + ...", somme))       # on mémorise la somme totale
        B[2 * n - 1] = -somme              # B(2n-1) est l'opposé de la somme
        etapes.append((f"B{2 * n - 1} = -somme", B[2 * n - 1]))  # on mémorise le résultat
    return etapes, B[2 * N - 1]            # renvoie les étapes et le résultat final


etapes = []                                # étapes du calcul en cours
affichees = 0                              # nombre d'étapes déjà montrées à l'écran
resultat_final = None                      # résultat du calcul en cours
N = 4                                      # valeur de n (4 = le cas de la Note G)


def lancer():                              # appelée par le bouton "Calculer"
    global etapes, affichees, resultat_final, N   # on modifie les variables définies plus haut
    try:                                   # on essaie de lire ce qui est écrit dans la case n
        N = int(spin.get())                # transforme le texte en nombre entier
    except ValueError:                     # si ce n'est pas un nombre...
        N = 4                              # ...on prend 4 par défaut
    N = max(1, min(10, N))                 # on force n à rester entre 1 et 10
    etapes, resultat_final = calculer(N)   # on calcule toutes les étapes
    affichees = 0                          # aucune étape n'est encore affichée
    tableau.delete(*tableau.get_children())  # on vide le tableau
    label_resultat.config(text="")         # on efface l'ancien résultat
    suivante()                             # on affiche la première étape


def suivante():                            # appelée par le bouton "Étape suivante"
    global affichees                       # on modifie le compteur d'étapes affichées
    if affichees >= len(etapes):           # si tout est déjà affiché...
        return                             # ...on ne fait rien
    operation, valeur = etapes[affichees]  # on récupère la prochaine étape
    affichees = affichees + 1              # on compte cette étape comme affichée
    tableau.insert("", "end", values=(affichees, operation, valeur))  # on ajoute une ligne au tableau
    if affichees == len(etapes):           # si c'était la dernière étape...
        label_resultat.config(text=f"Résultat : B{2 * N - 1} (notation d'Ada) = {resultat_final}, "
                                   f"soit le nombre de Bernoulli moderne B{2 * N}.")  # ...on annonce le résultat


def tout_afficher():                       # appelée par le bouton "Tout afficher"
    while affichees < len(etapes):         # tant qu'il reste des étapes...
        suivante()                         # ...on affiche la suivante


# ---------- Fenêtre principale ----------
fenetre = tk.Tk()                          # crée la fenêtre
fenetre.title("Deux esprits, une machine")  # titre de la fenêtre
fenetre.geometry("780x580")                # taille de la fenêtre (largeur x hauteur)
fenetre.configure(bg=PAPIER)               # couleur de fond de la fenêtre

style = ttk.Style()                        # objet pour régler l'apparence des widgets ttk
style.theme_use("clam")                    # thème qui accepte les couleurs personnalisées
style.configure("TFrame", background=PAPIER)  # fond des cadres
style.configure("TNotebook", background=PAPIER)  # fond de la zone d'onglets
style.configure("TNotebook.Tab", padding=(20, 8), font=("Georgia", 12))  # taille et police des onglets
style.map("TNotebook.Tab", background=[("selected", BORDEAUX)], foreground=[("selected", "white")])  # onglet actif en bordeaux
style.configure("Treeview.Heading", background=BORDEAUX, foreground="white", font=("Georgia", 11, "bold"))  # en-tête du tableau
style.configure("Treeview", background="#FFFAF0", rowheight=24)  # fond et hauteur des lignes du tableau

tk.Label(fenetre, text="Deux esprits, une machine", font=("Georgia", 20, "bold"),
         bg=PAPIER, fg=BORDEAUX).pack(pady=(12, 0))  # grand titre en haut
tk.Label(fenetre, text="Mini-projet GP — Ada Lovelace & Alan Turing", font=("Georgia", 11, "italic"),
         bg=PAPIER).pack(pady=(0, 8))      # sous-titre

onglets = ttk.Notebook(fenetre)            # crée la zone avec les onglets
onglets.pack(fill="both", expand=True, padx=12, pady=8)  # la place dans la fenêtre
frame_ada = ttk.Frame(onglets)             # contenu de l'onglet Ada
frame_turing = ttk.Frame(onglets)          # contenu de l'onglet Turing
onglets.add(frame_ada, text="❧ Ada Lovelace")     # ajoute l'onglet Ada
onglets.add(frame_turing, text="❧ Alan Turing")   # ajoute l'onglet Turing

# ---------- Onglet Ada ----------
tk.Label(frame_ada, bg=PAPIER, justify="left", wraplength=700, font=("Georgia", 11),
         text="La Note G (1843) explique comment la machine de Babbage aurait pu calculer les nombres "
              "de Bernoulli. Choisis n : l'application refait le calcul d'Ada, opération par opération."
         ).pack(anchor="w", padx=10, pady=8)  # texte d'explication

ligne = tk.Frame(frame_ada, bg=PAPIER)     # une ligne pour ranger la case n et les boutons
ligne.pack(anchor="w", padx=10)            # on la place dans l'onglet
tk.Label(ligne, text="n =", bg=PAPIER, font=("Georgia", 12)).pack(side="left")  # petit texte "n ="
spin = tk.Spinbox(ligne, from_=1, to=10, width=4, font=("Georgia", 12))  # case avec flèches (1 à 10)
spin.delete(0, "end")                      # on efface la valeur par défaut
spin.insert(0, "4")                        # on met 4 au départ (cas de la Note G)
spin.pack(side="left", padx=6)             # on la place à côté du texte
for texte, action in [("Calculer", lancer), ("Étape suivante", suivante), ("Tout afficher", tout_afficher)]:  # pour chaque bouton
    tk.Button(ligne, text=texte, command=action, bg=BORDEAUX, fg="white",
              font=("Georgia", 11)).pack(side="left", padx=4)  # crée le bouton et le relie à sa fonction

tableau = ttk.Treeview(frame_ada, columns=("num", "operation", "valeur"), show="headings", height=11)  # tableau à 3 colonnes
tableau.heading("num", text="#")           # titre de la colonne 1
tableau.heading("operation", text="Opération")  # titre de la colonne 2
tableau.heading("valeur", text="Valeur")   # titre de la colonne 3
tableau.column("num", width=40, anchor="center")  # largeur de la colonne 1
tableau.column("operation", width=420)     # largeur de la colonne 2
tableau.column("valeur", width=160, anchor="e")   # largeur de la colonne 3 (alignée à droite)
tableau.pack(fill="x", padx=10, pady=10)   # place le tableau

label_resultat = tk.Label(frame_ada, text="", bg=PAPIER, fg=BORDEAUX, font=("Georgia", 12, "bold"),
                          wraplength=700, justify="left")  # zone où s'affiche le résultat
label_resultat.pack(anchor="w", padx=10)   # on la place sous le tableau
tk.Label(frame_ada, bg=PAPIER, justify="left", wraplength=700, font=("Georgia", 9, "italic"),
         text="Ada notait ses nombres B1, B3, B5, B7... qui correspondent aux nombres modernes B2, B4, B6, B8... "
              "Pour n = 4, on retrouve le résultat de la Note G."
         ).pack(anchor="w", padx=10, pady=6)  # note sur la numérotation

# ---------- Onglet Turing (à compléter par la binôme) ----------
# BINÔME : construis ici ton simulateur de machine de Turing (ruban, tête, boutons Pas / Lancer / Réinitialiser)

fenetre.geometry("780x720")                # ma partie a besoin d'un peu plus de hauteur (tableau des règles)

# --- Les programmes de la machine : (état, symbole lu) -> (symbole écrit, déplacement, nouvel état) ---
# D = droite, G = gauche, N = ne pas bouger, "_" = case vide, "STOP" = la machine s'arrête
TURING_PROGRAMMES = {                      # dictionnaire des programmes disponibles
    "Ajouter 1 à un nombre binaire": {     # premier programme : l'incrémentation
        "ruban": "1011",                   # contenu de départ proposé (1011 = 11 en décimal)
        "etat_depart": "aller_a_droite",   # état dans lequel la machine démarre
        "binaire": True,                   # ce programme travaille sur un nombre binaire (on affichera le décimal)
        "explication": "La tête va jusqu'au bout du nombre, puis revient en arrière en "
                       "transformant les 1 en 0 jusqu'à trouver un 0 (ou une case vide) à changer en 1.",  # texte affiché
        "regles": {                        # table de transitions du programme
            ("aller_a_droite", "0"): ("0", "D", "aller_a_droite"),  # sur un 0 : on le garde et on avance
            ("aller_a_droite", "1"): ("1", "D", "aller_a_droite"),  # sur un 1 : on le garde et on avance
            ("aller_a_droite", "_"): ("_", "G", "additionner"),     # fin du nombre : on recule et on additionne
            ("additionner", "1"): ("0", "G", "additionner"),        # 1 + 1 = 0, retenue : on recule
            ("additionner", "0"): ("1", "N", "STOP"),               # 0 + 1 = 1, plus de retenue : fini
            ("additionner", "_"): ("1", "N", "STOP"),               # case vide + retenue = 1 : fini
        },
    },
    "Inverser les bits": {                 # deuxième programme : le complément à un
        "ruban": "10110",                  # contenu de départ proposé
        "etat_depart": "inverser",         # état dans lequel la machine démarre
        "binaire": False,                  # pas de conversion décimale pour ce programme
        "explication": "La tête avance de gauche à droite et change chaque 0 en 1 et chaque 1 en 0.",  # texte affiché
        "regles": {                        # table de transitions du programme
            ("inverser", "0"): ("1", "D", "inverser"),              # 0 devient 1, on avance
            ("inverser", "1"): ("0", "D", "inverser"),              # 1 devient 0, on avance
            ("inverser", "_"): ("_", "N", "STOP"),                  # fin du nombre : on s'arrête
        },
    },
    "Addition unaire (111 0 11 = 3 + 2)": {  # troisième programme : additionner deux nombres en base 1
        "ruban": "111011",                 # 3 bâtons, un séparateur 0, puis 2 bâtons
        "etat_depart": "chercher_zero",    # état dans lequel la machine démarre
        "binaire": False,                  # ce n'est pas du binaire
        "explication": "Les nombres sont écrits avec des bâtons (3 = 111). La machine remplace le séparateur 0 "
                       "par un 1 pour coller les deux nombres, puis efface le dernier 1 en trop : 3 + 2 = 5.",  # texte affiché
        "regles": {                        # table de transitions du programme
            ("chercher_zero", "1"): ("1", "D", "chercher_zero"),    # on avance tant qu'on lit des bâtons
            ("chercher_zero", "0"): ("1", "D", "aller_au_bout"),    # le séparateur devient un bâton
            ("aller_au_bout", "1"): ("1", "D", "aller_au_bout"),    # on avance jusqu'à la fin du 2e nombre
            ("aller_au_bout", "_"): ("_", "G", "effacer"),          # fin trouvée : on recule d'une case
            ("effacer", "1"): ("_", "N", "STOP"),                   # on efface le bâton en trop : fini
        },
    },
    "Castor affairé (3 états)": {          # quatrième programme : un classique de la calculabilité
        "ruban": "",                       # le ruban de départ est entièrement vide
        "etat_depart": "A",                # état dans lequel la machine démarre
        "binaire": False,                  # pas de conversion décimale
        "explication": "Le « castor affairé » (busy beaver) part d'un ruban vide. Avec seulement 3 états, "
                       "il écrit six « 1 » avant de s'arrêter, en 13 pas exactement. Un petit programme, un long travail !",  # texte affiché
        "regles": {                        # table de transitions du programme
            ("A", "_"): ("1", "D", "B"),                            # A sur case vide : écrit 1, va à droite, état B
            ("A", "1"): ("1", "G", "C"),                            # A sur 1 : écrit 1, va à gauche, état C
            ("B", "_"): ("1", "G", "A"),                            # B sur case vide : écrit 1, va à gauche, état A
            ("B", "1"): ("1", "D", "B"),                            # B sur 1 : écrit 1, va à droite, reste en B
            ("C", "_"): ("1", "G", "B"),                            # C sur case vide : écrit 1, va à gauche, état B
            ("C", "1"): ("1", "D", "STOP"),                         # C sur 1 : écrit 1 et la machine s'arrête
        },
    },
}

ruban_t = {}                               # le ruban : position -> symbole (les cases absentes sont vides)
tete = 0                                   # position de la tête de lecture sur le ruban
etat_t = ""                                # état actuel de la machine
regles_t = {}                              # règles du programme en cours
programme_t = None                         # programme en cours (pour savoir s'il est binaire)
depart_t = ""                              # texte écrit sur le ruban au départ
nb_pas = 0                                 # nombre de pas déjà exécutés
fini_t = False                             # True quand la machine s'est arrêtée
minuteur = None                            # identifiant du minuteur du mode "Lancer" (None = pas de lancement)
LARGEUR_CASE = 46                          # largeur d'une case du ruban en pixels
NB_CASES = 15                              # nombre de cases visibles à l'écran (la tête est au milieu)


def turing_dessiner():                     # redessine le ruban, la tête et les informations
    canevas.delete("all")                  # on efface tout ce qui était dessiné
    milieu = NB_CASES // 2                 # numéro de la case centrale (celle de la tête)
    for i in range(NB_CASES):              # pour chaque case visible...
        pos = tete + i - milieu            # position réelle de cette case sur le ruban
        symbole = ruban_t.get(pos, "_")    # symbole écrit (ou "_" si la case est vide)
        x0 = 8 + i * LARGEUR_CASE          # bord gauche de la case
        couleur = "#E8D9A8" if i == milieu else "#FFFAF0"  # la case sous la tête est surlignée
        canevas.create_rectangle(x0, 20, x0 + LARGEUR_CASE, 66, fill=couleur, outline=OR, width=2)  # dessine la case
        canevas.create_text(x0 + LARGEUR_CASE / 2, 43, text=symbole, font=("Georgia", 18, "bold"), fill=BLEU)  # écrit le symbole
    xc = 8 + milieu * LARGEUR_CASE + LARGEUR_CASE / 2  # centre horizontal de la case centrale
    canevas.create_polygon(xc, 70, xc - 10, 92, xc + 10, 92, fill=BORDEAUX)  # triangle = la tête de lecture
    canevas.create_text(xc, 104, text="tête", font=("Georgia", 9, "italic"), fill=BORDEAUX)  # légende de la tête
    label_etat.config(text=f"État : {etat_t}      Pas : {nb_pas}")  # affiche l'état et le nombre de pas
    regle_active = (etat_t, ruban_t.get(tete, "_"))  # la règle qui va être appliquée (état + symbole lu)
    selection = tab_regles.selection()     # lignes actuellement surlignées dans le tableau des règles
    if selection:                          # s'il y en a...
        tab_regles.selection_remove(*selection)  # ...on enlève le surlignage précédent
    if not fini_t and regle_active in regles_t:  # si la machine tourne et qu'une règle correspond...
        identifiant = f"{regle_active[0]}|{regle_active[1]}"  # identifiant de la ligne de cette règle
        tab_regles.selection_set(identifiant)  # on surligne la règle active
        tab_regles.see(identifiant)        # on s'assure qu'elle est visible
    if fini_t:                             # si la machine est arrêtée...
        positions = sorted(p for p, s in ruban_t.items() if s != "_")  # positions des cases remplies
        contenu = "".join(ruban_t[p] for p in positions)  # contenu final du ruban
        message = f"Machine arrêtée en {nb_pas} pas. Ruban final : {contenu}"  # message de base
        if programme_t["binaire"] and depart_t != "" and contenu != "":  # si c'est un programme binaire...
            message += f"   ({int(depart_t, 2)} → {int(contenu, 2)} en décimal)"  # ...on ajoute la conversion décimale
        label_resultat_t.config(text=message)  # annonce le résultat
    else:                                  # sinon...
        label_resultat_t.config(text="")   # ...on n'affiche pas de résultat


def turing_charger():                      # appelée par "Réinitialiser" (remet le ruban au départ)
    global ruban_t, tete, etat_t, regles_t, programme_t, depart_t, nb_pas, fini_t, minuteur  # on modifie ces variables
    if minuteur is not None:               # si un lancement automatique est en cours...
        fenetre.after_cancel(minuteur)     # ...on l'arrête
        minuteur = None                    # et on note qu'il n'y en a plus
    programme_t = TURING_PROGRAMMES[choix_prog.get()]  # on récupère le programme choisi
    texte = "".join(c for c in saisie.get() if c in "01")  # on ne garde que les 0 et les 1 de la case de saisie
    if texte == "":                        # si la case est vide ou invalide...
        texte = programme_t["ruban"]       # ...on prend le ruban par défaut du programme
    saisie.delete(0, "end")                # on efface la case de saisie
    saisie.insert(0, texte)                # on y remet le texte nettoyé
    depart_t = texte                       # on mémorise le ruban de départ
    ruban_t = {i: c for i, c in enumerate(texte)}  # on écrit le texte sur le ruban à partir de la position 0
    tete = 0                               # la tête repart sur la première case
    etat_t = programme_t["etat_depart"]    # la machine revient à son état de départ
    regles_t = programme_t["regles"]       # on charge les règles du programme
    nb_pas = 0                             # on remet le compteur de pas à zéro
    fini_t = False                         # la machine n'est plus arrêtée
    label_explication.config(text=programme_t["explication"])  # on affiche l'explication du programme
    tab_regles.delete(*tab_regles.get_children())  # on vide le tableau des règles
    for (etat, lu), (ecrit, mouv, suivant) in regles_t.items():  # pour chaque règle du programme...
        tab_regles.insert("", "end", iid=f"{etat}|{lu}", values=(etat, lu, ecrit, mouv, suivant))  # ...on ajoute une ligne
    turing_dessiner()                      # on redessine le tout


def turing_choisir(evenement=None):        # appelée quand on change de programme dans la liste
    saisie.delete(0, "end")                # on efface la case de saisie
    saisie.insert(0, TURING_PROGRAMMES[choix_prog.get()]["ruban"])  # on y met le ruban par défaut du nouveau programme
    turing_charger()                       # on recharge la machine


def turing_pas():                          # appelée par le bouton "Pas" (exécute une seule transition)
    global tete, etat_t, nb_pas, fini_t    # on modifie ces variables
    if fini_t:                             # si la machine est déjà arrêtée...
        return                             # ...on ne fait rien
    symbole = ruban_t.get(tete, "_")       # symbole lu sous la tête
    if (etat_t, symbole) not in regles_t:  # si aucune règle ne correspond...
        fini_t = True                      # ...la machine s'arrête (bloquée)
        turing_dessiner()                  # on met l'écran à jour
        return                             # on sort de la fonction
    ecrit, mouvement, nouvel_etat = regles_t[(etat_t, symbole)]  # on lit la règle à appliquer
    ruban_t[tete] = ecrit                  # 1) on écrit le nouveau symbole sous la tête
    tete = tete + {"D": 1, "G": -1, "N": 0}[mouvement]  # 2) on déplace la tête
    etat_t = nouvel_etat                   # 3) on change d'état
    nb_pas = nb_pas + 1                    # on compte ce pas
    if etat_t == "STOP":                   # si on arrive à l'état d'arrêt...
        fini_t = True                      # ...la machine est terminée
    turing_dessiner()                      # on redessine le ruban


def turing_boucle():                       # exécute un pas puis se rappelle toute seule
    global minuteur                        # on modifie le minuteur
    turing_pas()                           # on exécute un pas
    if fini_t:                             # si la machine est arrêtée...
        minuteur = None                    # ...on n'a plus de minuteur
    else:                                  # sinon...
        minuteur = fenetre.after(int(vitesse.get()), turing_boucle)  # ...on recommence après le délai du curseur


def turing_lancer():                       # appelée par le bouton "Lancer" (exécution automatique)
    if minuteur is None and not fini_t:    # seulement si rien ne tourne déjà et que ce n'est pas fini
        turing_boucle()                    # on démarre la boucle


def turing_pause():                        # appelée par le bouton "Pause" (arrête le mode automatique)
    global minuteur                        # on modifie le minuteur
    if minuteur is not None:               # si un lancement automatique est en cours...
        fenetre.after_cancel(minuteur)     # ...on l'arrête
        minuteur = None                    # et on note qu'il n'y en a plus


tk.Label(frame_turing, bg=PAPIER, justify="left", wraplength=700, font=("Georgia", 11),
         text="En 1936, Turing imagine une machine abstraite : un ruban, une tête de lecture et une table de règles. "
              "Choisis un programme puis fais-le tourner pas à pas : la règle utilisée est surlignée dans le tableau."
         ).pack(anchor="w", padx=10, pady=8)  # texte d'explication

ligne_t = tk.Frame(frame_turing, bg=PAPIER)  # une ligne pour ranger le programme, la saisie et les boutons
ligne_t.pack(anchor="w", padx=10)          # on la place dans l'onglet
choix_prog = ttk.Combobox(ligne_t, values=list(TURING_PROGRAMMES.keys()), state="readonly",
                          width=30, font=("Georgia", 11))  # liste déroulante des programmes
choix_prog.set("Ajouter 1 à un nombre binaire")  # programme choisi au départ
choix_prog.bind("<<ComboboxSelected>>", turing_choisir)  # quand on change, on recharge la machine
choix_prog.pack(side="left")               # on la place à gauche
tk.Label(ligne_t, text="Ruban :", bg=PAPIER, font=("Georgia", 12)).pack(side="left", padx=(10, 4))  # petit texte "Ruban :"
saisie = tk.Entry(ligne_t, width=10, font=("Georgia", 12))  # case pour écrire le nombre binaire de départ
saisie.insert(0, "1011")                   # valeur de départ
saisie.pack(side="left")                   # on la place à côté du texte
for texte, action in [("Pas", turing_pas), ("Lancer", turing_lancer), ("Pause", turing_pause),
                      ("Réinitialiser", turing_charger)]:  # pour chaque bouton
    tk.Button(ligne_t, text=texte, command=action, bg=BLEU, fg="white",
              font=("Georgia", 11)).pack(side="left", padx=3)  # crée le bouton et le relie à sa fonction

vitesse = tk.Scale(frame_turing, from_=50, to=1000, orient="horizontal", length=260, bg=PAPIER,
                   highlightthickness=0, font=("Georgia", 9), label="Délai entre deux pas (ms)")  # curseur de vitesse
vitesse.set(450)                           # délai de départ : 450 ms
vitesse.pack(anchor="w", padx=10, pady=(6, 0))  # on le place sous les boutons

canevas = tk.Canvas(frame_turing, width=LARGEUR_CASE * NB_CASES + 16, height=115, bg=PAPIER,
                    highlightthickness=0)  # zone de dessin du ruban
canevas.pack(padx=10, pady=6)              # on la place sous le curseur

label_etat = tk.Label(frame_turing, text="", bg=PAPIER, fg=BLEU, font=("Georgia", 12, "bold"))  # affiche l'état et les pas
label_etat.pack(anchor="w", padx=10)       # on la place sous le ruban
label_resultat_t = tk.Label(frame_turing, text="", bg=PAPIER, fg=BORDEAUX, font=("Georgia", 12, "bold"),
                            wraplength=700, justify="left")  # zone où s'affiche le résultat de la machine
label_resultat_t.pack(anchor="w", padx=10, pady=4)  # on la place sous l'état

tab_regles = ttk.Treeview(frame_turing, columns=("etat", "lu", "ecrit", "mouv", "suivant"), show="headings",
                          height=6, selectmode="none")  # tableau des règles du programme (la règle active est surlignée)
for colonne, titre, largeur in [("etat", "État", 150), ("lu", "Symbole lu", 110), ("ecrit", "Écrit", 90),
                                ("mouv", "Déplacement", 110), ("suivant", "Nouvel état", 150)]:  # pour chaque colonne
    tab_regles.heading(colonne, text=titre)  # on met son titre
    tab_regles.column(colonne, width=largeur, anchor="center")  # on règle sa largeur
tab_regles.pack(fill="x", padx=10, pady=4)  # on place le tableau des règles

label_explication = tk.Label(frame_turing, text="", bg=PAPIER, justify="left", wraplength=700,
                             font=("Georgia", 9, "italic"))  # explique ce que fait le programme choisi
label_explication.pack(anchor="w", padx=10, pady=6)  # on la place en bas de l'onglet

turing_charger()                           # prépare la machine de Turing au démarrage

lancer()                                   # premier calcul au démarrage (n = 4)
fenetre.mainloop()                         # lance la fenêtre et attend les clics
