import tkinter as tk
from tkinter import Menu, Toplevel, Label, Entry, Button

import time
import sys
import RPi.GPIO as GPIO
from hx711v0_5_1 import HX711

hx = HX711(5, 6)
hx.setReadingFormat("MSB", "MSB")


# Fonction pour ouvrir la fenêtre de configuration de la balance
def ouvrir_config_balance():
    fenetre_balance = Toplevel(root)
    fenetre_balance.title("Configuration Balance")
    fenetre_balance.geometry("300x200")

    Label(fenetre_balance, text="Poids:").pack(pady=5)
    lblPoids = Label(fenetre_balance, text="")
    lblPoids.pack(pady=5)

    def getRawBytesAndPrintAll():
        rawBytes = hx.getRawBytes()
        longValue = hx.rawBytesToLong(rawBytes)
        longWithOffsetValue = hx.rawBytesToLongWithOffset(rawBytes)
        weightValue = hx.rawBytesToWeight(rawBytes)
        lblPoids.configure(text = weightValue)
        print(f"[INFO] POLLING_BASED | longValue: {longValue} | longWithOffsetValue: {longWithOffsetValue} | weight (grams): {weightValue}")

    def offSet():
        print("[INFO] Automatically setting the offset.")
        hx.autosetOffset()
        offsetValue = hx.getOffset()
        print(f"[INFO] Setting the 'offSet' at {offsetValue}.")
        referenceUnit = 1
        print(f"[INFO] Setting the 'referenceUnit' at {referenceUnit}.")
        hx.setReferenceUnit(referenceUnit)
        print(f"[INFO] Finished setting the 'referenceUnit' at {referenceUnit}.")

        
    btn_offSet = Button(fenetre_balance, text="OffSet", command=offSet)
    btn_offSet.pack(pady=10) 

    def ReferenceUnit():
        rawBytes = hx.getRawBytes()
        longValue = hx.rawBytesToLong(rawBytes)
        longWithOffsetValue = hx.rawBytesToLongWithOffset(rawBytes)

        referenceUnit = longWithOffsetValue / 1000
        print(f"[INFO] Setting the 'referenceUnit' at {referenceUnit}.")
        hx.setReferenceUnit(referenceUnit)
        print(f"[INFO] Finished setting the 'referenceUnit' at {referenceUnit}.")

        
    btn_offSet = Button(fenetre_balance, text="1000g", command=ReferenceUnit)
    btn_offSet.pack(pady=10) 


    def scale():
        try:
            getRawBytesAndPrintAll()
            
        except (KeyboardInterrupt, SystemExit):
            GPIO.cleanup()
            print("[INFO] 'KeyboardInterrupt Exception' detected. Cleaning and exiting...")

    btn_test = Button(fenetre_balance, text="Tester la balance", command=scale)
    btn_test.pack(pady=10)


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
