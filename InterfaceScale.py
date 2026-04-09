import tkinter as tk
from tkinter import Menu, Toplevel, Label, Entry, Button

# Fonction pour ouvrir la fenêtre de configuration de la balance
def ouvrir_config_balance():
    fenetre_balance = Toplevel(root)
    fenetre_balance.title("Configuration Balance")
    fenetre_balance.geometry("300x200")

    Label(fenetre_balance, text="Port COM:").pack(pady=5)
    port_entry = Entry(fenetre_balance)
    port_entry.pack()

    Label(fenetre_balance, text="Vitesse (baud rate):").pack(pady=5)
    baud_entry = Entry(fenetre_balance)
    baud_entry.pack()

    def enregistrer():
        port = port_entry.get()
        baud = baud_entry.get()
        print(f"Config enregistrée: Port={port}, Baud={baud}")
        fenetre_balance.destroy()

    btn_save = Button(fenetre_balance, text="Enregistrer", command=enregistrer)
    btn_save.pack(pady=10)



# Fenêtre principale
root = tk.Tk()
root.title("Mon Application")
root.geometry("400x300")

# Barre de menu
menu_bar = Menu(root)

# Menu Fichier
menu_fichier = Menu(menu_bar, tearoff=0)
menu_fichier.add_command(label="Quitter", command=root.quit)
menu_bar.add_cascade(label="Fichier", menu=menu_fichier)

# Menu Paramètre
menu_param = Menu(menu_bar, tearoff=0)

# Sous-menu Balance
menu_param.add_command(label="Balance", command=ouvrir_config_balance)

menu_bar.add_cascade(label="Paramètre", menu=menu_param)

# Ajouter la barre de menu à la fenêtre
root.config(menu=menu_bar)

# Lancer l'application
root.mainloop()
