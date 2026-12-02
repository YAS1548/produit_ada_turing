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
tk.Label(frame_turing, text="À compléter : simulateur de machine de Turing.", bg=PAPIER,
         font=("Georgia", 12, "italic")).pack(padx=10, pady=20)  # texte provisoire


# =====================================================================
#   PARTIE TURING
# =====================================================================
for widget in frame_turing.winfo_children():   # on retire le texte provisoire de l'onglet Turing
    widget.destroy()                           # (sans toucher au code de la binôme)
fenetre.geometry("800x720")                    # fenêtre plus grande pour le simulateur

# Une machine de Turing = un ruban infini de cases + une tête de lecture/écriture + un état.
# À chaque pas, la machine regarde (état, symbole lu) et applique UNE règle :
#       (état, symbole lu)  ->  (symbole à écrire, déplacement G/D, nouvel état)
# Le symbole "_" représente une case vide. L'état "STOP" arrête la machine.

VIDE = "_"                                 # symbole d'une case vide
STOP = "STOP"                              # état d'arrêt

PROGRAMMES = {                             # les trois programmes proposés dans la liste déroulante
    "Incrément binaire (+1)": {
        "description": "Ajoute 1 à un nombre binaire. La tête va tout à droite, puis remonte en propageant la retenue.",
        "entree": "1011",                  # 1011 (= 11) deviendra 1100 (= 12)
        "depart": "q0",                    # état de départ
        "regles": {                        # (état, lu) : (écrit, déplacement, nouvel état)
            ("q0", "0"): ("0", "D", "q0"),     # q0 : on avance vers la droite sans rien changer
            ("q0", "1"): ("1", "D", "q0"),
            ("q0", VIDE): (VIDE, "G", "q1"),   # fin du nombre : on revient en arrière en q1
            ("q1", "1"): ("0", "G", "q1"),     # q1 : 1 + retenue = 0, la retenue continue
            ("q1", "0"): ("1", "G", STOP),     # 0 + retenue = 1, plus de retenue : fini
            ("q1", VIDE): ("1", "G", STOP),    # on a dépassé le début (ex : 111 -> 1000)
        },
    },
    "Addition unaire (a + b)": {
        "description": "Additionne deux nombres écrits en bâtons (111+11 = 3+2). On remplace '+' par 1, puis on efface un 1.",
        "entree": "111+11",                # 3 + 2 -> 11111 (5 bâtons)
        "depart": "q0",
        "regles": {
            ("q0", "1"): ("1", "D", "q0"),     # q0 : on avance sur les bâtons du premier nombre
            ("q0", "+"): ("1", "D", "q1"),     # on remplace '+' par un bâton
            ("q1", "1"): ("1", "D", "q1"),     # q1 : on avance sur le deuxième nombre
            ("q1", VIDE): (VIDE, "G", "q2"),   # fin : on recule d'une case
            ("q2", "1"): (VIDE, "G", STOP),    # on efface le bâton en trop : fini
        },
    },
    "Castor affairé à 3 états": {
        "description": "Célèbre machine (Busy Beaver) : sur un ruban vide, elle écrit six 1 puis s'arrête.",
        "entree": "",                      # ruban vide au départ
        "depart": "A",
        "regles": {
            ("A", VIDE): ("1", "D", "B"),
            ("A", "1"): ("1", "D", STOP),
            ("B", VIDE): (VIDE, "D", "C"),
            ("B", "1"): ("1", "D", "B"),
            ("C", VIDE): ("1", "G", "C"),
            ("C", "1"): ("1", "G", "A"),
        },
    },
}

NB_CASES = 13                              # nombre de cases visibles à l'écran (impair : la tête est au centre)
TAILLE = 50                                # largeur d'une case en pixels

t_ruban = {}                               # le ruban : dictionnaire {position: symbole} (absent = case vide)
t_tete = 0                                 # position de la tête
t_etat = "q0"                              # état courant
t_pas = 0                                  # nombre de pas déjà faits
t_prog = None                              # le programme actuellement chargé
t_en_marche = False                        # True quand le mode "Lancer" automatique tourne
t_tache = None                             # identifiant de la tâche programmée par after() (pour pouvoir l'annuler)
changement_programme = [True]              # True = on doit prendre l'entrée par défaut du programme


def t_dessiner():                          # redessine le ruban, la tête et l'état
    canevas.delete("all")                  # on efface tout le dessin précédent
    milieu = NB_CASES // 2                 # indice de la case centrale (celle de la tête)
    for i in range(NB_CASES):              # pour chaque case visible
        pos = t_tete + i - milieu          # position réelle de cette case sur le ruban
        x0 = 10 + i * TAILLE               # bord gauche de la case
        couleur = "#FFFAF0" if i != milieu else "#F3D9A4"   # la case sous la tête est surlignée
        canevas.create_rectangle(x0, 30, x0 + TAILLE, 30 + TAILLE, fill=couleur, outline=BLEU, width=2)  # la case
        canevas.create_text(x0 + TAILLE / 2, 30 + TAILLE / 2, text=t_ruban.get(pos, VIDE),
                            font=("Georgia", 20, "bold"), fill=BLEU)   # le symbole dans la case
        canevas.create_text(x0 + TAILLE / 2, 20, text=str(pos), font=("Georgia", 8), fill=OR)  # numéro de la case
    xc = 10 + milieu * TAILLE + TAILLE / 2  # centre de la case de la tête
    canevas.create_polygon(xc, 86, xc - 12, 108, xc + 12, 108, fill=BORDEAUX)  # flèche = la tête
    canevas.create_text(xc, 122, text=f"état : {t_etat}", font=("Georgia", 12, "bold"), fill=BORDEAUX)  # état courant
    label_pas.config(text=f"Pas : {t_pas}")  # met à jour le compteur de pas


def t_contenu():                           # renvoie ce qui est écrit sur le ruban (sans les vides), de gauche à droite
    positions = sorted(p for p, s in t_ruban.items() if s != VIDE)   # positions non vides, triées
    return "".join(t_ruban[p] for p in positions)                    # on colle les symboles


def t_charger(*_):                         # charge le programme choisi et remet la machine à zéro
    global t_ruban, t_tete, t_etat, t_pas, t_prog
    t_arreter()                            # on coupe le mode automatique s'il tournait
    t_prog = PROGRAMMES[choix.get()]       # programme sélectionné dans la liste
    if changement_programme[0] or entree.get() == "":
        texte = t_prog["entree"]           # entrée par défaut du programme
        entree.delete(0, "end")            # on met à jour la case de saisie
        entree.insert(0, texte)
    else:
        texte = entree.get()               # l'utilisateur a tapé son propre ruban
    changement_programme[0] = False
    t_ruban = {i: s for i, s in enumerate(texte) if s != VIDE}   # on écrit l'entrée sur le ruban à partir de la case 0
    t_tete = 0                             # la tête démarre sur la première case
    t_etat = t_prog["depart"]              # on se place dans l'état de départ
    t_pas = 0                              # aucun pas fait
    label_desc.config(text=t_prog["description"])   # description du programme
    label_info.config(text="Machine prête. Clique sur « Pas » ou « Lancer ».")  # message
    label_res.config(text="")              # on efface l'ancien résultat
    t_remplir_regles()                     # on affiche la table des règles
    t_dessiner()                           # on dessine


def t_remplir_regles():                    # remplit le tableau des règles du programme
    table.delete(*table.get_children())    # on vide le tableau
    for (etat, lu), (ecrit, dep, nouveau) in t_prog["regles"].items():   # pour chaque règle
        table.insert("", "end", iid=f"{etat}|{lu}", values=(etat, lu, ecrit, dep, nouveau))  # une ligne par règle


def t_un_pas():                            # exécute UN pas de la machine ; renvoie True si elle peut continuer
    global t_tete, t_etat, t_pas
    if t_etat == STOP:                     # déjà arrêtée ?
        return False
    lu = t_ruban.get(t_tete, VIDE)         # symbole sous la tête
    regle = t_prog["regles"].get((t_etat, lu))   # on cherche la règle correspondante
    if regle is None:                      # pas de règle : la machine est bloquée
        label_info.config(text=f"Aucune règle pour ({t_etat}, {lu}) : la machine se bloque.")
        t_arreter()
        return False
    ecrit, dep, nouveau = regle            # on lit la règle
    if ecrit == VIDE:                      # écrire "vide" = effacer la case
        t_ruban.pop(t_tete, None)
    else:
        t_ruban[t_tete] = ecrit            # sinon on écrit le symbole
    cle = f"{t_etat}|{lu}"                 # identifiant de la règle utilisée (pour la surligner)
    t_tete += 1 if dep == "D" else -1      # on déplace la tête (D = droite, G = gauche)
    label_info.config(text=f"({t_etat}, {lu}) → écrire « {ecrit} », aller à {'droite' if dep == 'D' else 'gauche'}, état {nouveau}")
    t_etat = nouveau                       # on change d'état
    t_pas += 1                             # un pas de plus
    if table.exists(cle):                  # on surligne la règle qui vient d'être appliquée
        table.selection_set(cle)
        table.see(cle)
    t_dessiner()                           # on redessine
    if t_etat == STOP:                     # si la machine s'est arrêtée...
        label_res.config(text=f"Arrêt en {t_pas} pas. Ruban final : {t_contenu()}")  # ...on annonce le résultat
        t_arreter()
        return False
    return True


def t_boucle():                            # répète t_un_pas() automatiquement tant que le mode "Lancer" est actif
    global t_tache
    if not t_en_marche:                    # si on a mis en pause, on s'arrête
        return
    if t_un_pas():                         # un pas ; s'il reste des pas à faire...
        t_tache = fenetre.after(int(vitesse.get()), t_boucle)   # ...on reprogramme le suivant après un délai


def t_lancer():                            # bouton "Lancer / Pause"
    global t_en_marche
    if t_en_marche:                        # déjà en marche ? alors on met en pause
        t_arreter()
        return
    if t_etat == STOP:                     # machine terminée : rien à lancer
        return
    t_en_marche = True                     # on active le mode automatique
    bouton_lancer.config(text="⏸ Pause")   # le bouton devient "Pause"
    t_boucle()                             # on démarre


def t_arreter():                           # coupe le mode automatique
    global t_en_marche, t_tache
    t_en_marche = False
    if t_tache is not None:                # si un pas était programmé, on l'annule
        fenetre.after_cancel(t_tache)
        t_tache = None
    bouton_lancer.config(text="▶ Lancer")


def t_changer_programme(*_):               # appelée quand on change de programme dans la liste
    changement_programme[0] = True         # on force l'entrée par défaut du nouveau programme
    t_charger()


# ---------- Onglet Turing : interface ----------
tk.Label(frame_turing, bg=PAPIER, justify="left", wraplength=720, font=("Georgia", 11),
         text="En 1936, Turing imagine une machine abstraite : un ruban, une tête et une table de règles. "
              "Choisis un programme, puis fais-le tourner pas à pas pour voir la tête lire, écrire et se déplacer."
         ).pack(anchor="w", padx=10, pady=(8, 4))   # texte d'introduction

ligne_choix = tk.Frame(frame_turing, bg=PAPIER)    # ligne : choix du programme + ruban de départ
ligne_choix.pack(anchor="w", padx=10, pady=2)
tk.Label(ligne_choix, text="Programme :", bg=PAPIER, font=("Georgia", 11)).pack(side="left")
choix = ttk.Combobox(ligne_choix, values=list(PROGRAMMES.keys()), state="readonly", width=26, font=("Georgia", 11))  # liste déroulante
choix.current(0)                           # premier programme sélectionné
choix.pack(side="left", padx=6)
choix.bind("<<ComboboxSelected>>", t_changer_programme)   # quand on change de programme, on recharge
tk.Label(ligne_choix, text="Ruban :", bg=PAPIER, font=("Georgia", 11)).pack(side="left", padx=(10, 0))
entree = tk.Entry(ligne_choix, width=14, font=("Georgia", 12))   # case pour taper le contenu initial du ruban
entree.pack(side="left", padx=6)

label_desc = tk.Label(frame_turing, text="", bg=PAPIER, fg=BLEU, font=("Georgia", 10, "italic"),
                      wraplength=720, justify="left")    # description du programme choisi
label_desc.pack(anchor="w", padx=10, pady=2)

canevas = tk.Canvas(frame_turing, width=NB_CASES * TAILLE + 20, height=135, bg=PAPIER, highlightthickness=0)  # zone de dessin du ruban
canevas.pack(padx=10, pady=4)

ligne_boutons = tk.Frame(frame_turing, bg=PAPIER)  # ligne des boutons de commande
ligne_boutons.pack(anchor="w", padx=10, pady=2)
tk.Button(ligne_boutons, text="Pas", command=t_un_pas, bg=BLEU, fg="white", font=("Georgia", 11)).pack(side="left", padx=4)
bouton_lancer = tk.Button(ligne_boutons, text="▶ Lancer", command=t_lancer, bg=BLEU, fg="white", font=("Georgia", 11))
bouton_lancer.pack(side="left", padx=4)
tk.Button(ligne_boutons, text="Réinitialiser", command=t_charger, bg=BORDEAUX, fg="white",
          font=("Georgia", 11)).pack(side="left", padx=4)
tk.Label(ligne_boutons, text="Délai (ms) :", bg=PAPIER, font=("Georgia", 10)).pack(side="left", padx=(14, 0))
vitesse = tk.Scale(ligne_boutons, from_=50, to=1000, orient="horizontal", length=140, bg=PAPIER,
                   highlightthickness=0)   # curseur de vitesse : petit délai = rapide
vitesse.set(400)
vitesse.pack(side="left")
label_pas = tk.Label(ligne_boutons, text="Pas : 0", bg=PAPIER, fg=BLEU, font=("Georgia", 11, "bold"))  # compteur de pas
label_pas.pack(side="left", padx=14)

label_info = tk.Label(frame_turing, text="", bg=PAPIER, font=("Georgia", 10), wraplength=720, justify="left")  # dernière action
label_info.pack(anchor="w", padx=10, pady=2)
label_res = tk.Label(frame_turing, text="", bg=PAPIER, fg=BORDEAUX, font=("Georgia", 12, "bold"),
                     wraplength=720, justify="left")     # résultat final
label_res.pack(anchor="w", padx=10)

table = ttk.Treeview(frame_turing, columns=("etat", "lu", "ecrit", "dep", "nouveau"), show="headings", height=6)  # table des règles
for col, titre in [("etat", "État"), ("lu", "Lu"), ("ecrit", "Écrit"), ("dep", "Déplacement"), ("nouveau", "Nouvel état")]:
    table.heading(col, text=titre)         # titre de chaque colonne
    table.column(col, width=110, anchor="center")
table.pack(fill="x", padx=10, pady=6)      # place la table des règles

t_charger()                                # charge le premier programme de Turing au démarrage

lancer()                                   # premier calcul au démarrage (n = 4)
fenetre.mainloop()                         # lance la fenêtre et attend les clics
