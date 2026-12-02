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

lancer()                                   # premier calcul au démarrage (n = 4)
fenetre.mainloop()                         # lance la fenêtre et attend les clics
