import tkinter as tk
import random

choix = ("pierre", "feuille", "ciseaux")

def jouer(choix_joueur):
    ordi = random.choice(choix)
    if choix_joueur == ordi:
        return "Egalité"
    elif (choix_joueur == "pierre" and ordi == "ciseaux") or\
         (choix_joueur == "feuille" and ordi == "pierre") or\
         (choix_joueur == "ciseaux" and ordi == "feuille"):
        resultat = "Gagné"
    else:
        resultat = "Perdu"
    
    lbl_resultat.config(text=f"Toi: {choix_joueur}\n  Ordi:{ordi}\n{resultat}")



app = tk.Tk()
app.geometry("360x400")
app.title("THE RCK: ROCK PAPER SCISSORS Game")
app.configure(bg="lightblue")
lbl_titre = tk.Label(app, text="WELCOME TO RCK !", font=('Cambria',30))
lbl_titre.pack()

lbl_choix = tk.Label(app, text='A toi de choisir !(Pierre, Feuille ou Ciseaux) : ', font=("Arial", 25), bg='lightblue', fg='Blue')
lbl_choix.pack(pady=60)

frame_boutons = tk.Frame(app, bg="lightblue")
frame_boutons.pack(padx=80)

icon_pierre = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Pierre.png")
icon_feuille = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Feuille.png")
icon_ciseaux = tk.PhotoImage(file=r"C:\Users\NOOR & KARRISSY\Pictures\Saved Pictures\Ciseaux.png")
def new_func(icon_pierre, icon_feuille, icon_ciseaux):
    icon_pierre = icon_pierre.subsample(3, 3)
    icon_feuille = icon_feuille.subsample(3, 3)
    icon_ciseaux = icon_ciseaux.subsample(3, 3)
    return icon_pierre, icon_feuille, icon_ciseaux

icon_pierre, icon_feuille, icon_ciseaux = new_func(icon_pierre, icon_feuille, icon_ciseaux)

btn_pierre = tk.Button(frame_boutons, image= icon_pierre, command=lambda:jouer("pierre"))
btn_pierre.pack(side=tk.LEFT, pady=10)

btn_feuille = tk.Button(frame_boutons, image= icon_feuille, command=lambda:jouer("feuille"))
btn_feuille.pack(side=tk.LEFT, pady=40)

btn_ciseaux = tk.Button(frame_boutons, image= icon_ciseaux, command=lambda:jouer("ciseaux"))
btn_ciseaux.pack(side=tk.LEFT, pady=70)

lbl_resultat = tk.Label(app, text="",font=('Cambria',25))
lbl_resultat.pack(pady=20)





app.mainloop()