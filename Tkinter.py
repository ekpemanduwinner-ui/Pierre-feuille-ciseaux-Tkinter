import tkinter as tk
import random


choix = ("Pierre", "Feuille", "Ciseaux")

def jouer(choix_joueur):
    ordi = random.choice(choix)
    if choix_joueur == ordi:
        return "Egalité"
    elif (choix_joueur == "Pierre" and ordi == "Ciseaux") or\
         (choix_joueur == "Feuille" and ordi == "Pierre") or\
         (choix_joueur == "Ciseaux" and ordi == "Feuille"):
        resultat = "Gagné"
    else:
        resultat = "Perdu"

    verdict = (f"Toi: {choix_joueur}\n  Ordi:{ordi}\n{resultat}")


def lancer_jeu():
    premiere_fenetre = tk.Toplevel(app)
    premiere_fenetre.title("RCK : Jeu Pierre Feuille Ciseaux")
    premiere_fenetre.geometry("1368x768")
    premiere_fenetre.config(bg="lightblue")

    score_joueur = tk.IntVar(value=0)
    score_ordi = tk.IntVar(value=0)

    lbl_choix = tk.Label(premiere_fenetre, text='À toi de choisir ! (Pierre, Feuille ou Ciseaux) : ', font=("Arial", 25), bg='lightblue', fg='Blue')
    lbl_choix.pack(pady=60)

    frame_boutons = tk.Frame(premiere_fenetre, bg="lightblue")
    frame_boutons.pack(padx=80)

    icon_pierre = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Pierre.png").subsample(3, 3)
    icon_feuille = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Feuille.png").subsample(3, 3)
    icon_ciseaux = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Ciseaux.png").subsample(3, 3)

    premiere_fenetre.icon_pierre = icon_pierre
    premiere_fenetre.icon_feuille = icon_feuille 
    premiere_fenetre.icon_ciseaux = icon_ciseaux


    def jouer_et_afficher(choix_joueur):
        if score_joueur.get() >= 3 or score_ordi.get() >= 3:
            return
        
        ordi = random.choice(choix)
        if choix_joueur == ordi:
            return "Egalité"
        elif (choix_joueur == "Pierre" and ordi == "Ciseaux") or\
             (choix_joueur == "Feuille" and ordi == "Pierre") or\
             (choix_joueur == "Ciseaux" and ordi == "Feuille"):
            resultat = "Gagné"
            score_joueur.set(score_joueur.get() + 1)
        else:
            resultat = "Perdu"
            score_ordi.set(score_ordi.get() + 1)

        lbl_resultat_jeu.config(text=f"Toi: {choix_joueur}\n  Ordi:{ordi}\n{resultat}")
        lbl_score.config(text=f"Score joueur:{score_joueur.get()}  |  Score ordi:{score_ordi.get()}")

        if score_joueur.get() == 3:
            print("Bravo tu as gagné la partie")
            desactiver_boutons()
        elif score_ordi.get() == 3:
            print("Dommage l'ordi a gagné la partie")
            desactiver_boutons()

    
    def desactiver_boutons():
        btn_pierre.config(state=tk.DISABLED)
        btn_feuille.config(state=tk.DISABLED)
        btn_ciseaux.config(state=tk.DISABLED)

    
    def reset_jeu():
        score_joueur.set(0)
        score_ordi.set(0)
        lbl_resultat_jeu.config(text="")
        lbl_score.config(text=f"Score joueur: 0  |  Score ordi: 0")
        btn_pierre.config(state=tk.NORMAL)
        btn_feuille.config(state=tk.NORMAL)
        btn_ciseaux.config(state=tk.NORMAL)

    lbl_resultat_jeu = tk.Label(premiere_fenetre, text="",font=('Cambria',25))
    lbl_resultat_jeu.pack(pady=30)

    lbl_score = tk.Label(premiere_fenetre, text=f"Score joueur:{score_joueur.get()} | Score ordi:{score_ordi.get()}", font=("Cambria",25))
    lbl_score.pack(pady=30)

    btn_pierre = tk.Button(frame_boutons, image= icon_pierre, command=lambda:jouer_et_afficher("Pierre"))
    btn_pierre.pack(side=tk.LEFT, pady=20)

    btn_feuille = tk.Button(frame_boutons, image= icon_feuille, command=lambda:jouer_et_afficher("Feuille"))
    btn_feuille.pack(side=tk.LEFT, pady=20)

    btn_ciseaux = tk.Button(frame_boutons, image= icon_ciseaux, command=lambda:jouer_et_afficher("Ciseaux"))
    btn_ciseaux.pack(side=tk.LEFT, pady=20)

    btn_reset = tk.Button(premiere_fenetre, text="RESET", font=("Cambria",25), command=reset_jeu)
    btn_reset.pack(side=tk.BOTTOM)

def quitter_jeu():
    app.destroy()


app = tk.Tk()
app.geometry("400x400")
app.resizable(False, False)
app.title("RCK : Jeu Pierre Feuille Ciseaux")
app.configure(bg="lightblue")
window_icon = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Jeu.png")
app.iconphoto(True, window_icon)

lbl_titre = tk.Label(app, text="BIENVENUE SUR RCK !", font=('Cambria',30))
lbl_titre.pack()

btn_jouer = tk.Button(app, text="JOUER", font=("Cambria",20), command= lancer_jeu)
btn_jouer.pack(pady=50)

btn_exit = tk.Button(app, text="EXIT", font=("Cambria",20), command= quitter_jeu)
btn_exit.pack(pady=50)

app.mainloop()