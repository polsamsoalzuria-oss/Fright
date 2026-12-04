import tkinter as tk
from tkinter import messagebox
from api_login import *
import subprocess
import sys

app = "fright"

def login():
    usuari = entrada_usuari.get()
    contrasenya = entrada_contrasenya.get()

    try:
        if api_login(app, usuari, contrasenya):
            ventana.destroy()
            subprocess.Popen([sys.executable, "FrightFight.py.py"])
        else:
            messagebox.showerror("Error", "Usuari o contrasenya incorrectes")
    except Exception as e:
        messagebox.showerror("Error", str(e))


def registro():
    usuari = entrada_usuari.get()
    contrasenya = entrada_contrasenya.get()

    try:
        if api_register(app, usuari, contrasenya):
            messagebox.showinfo("Registre", "Usuari registrat correctament")
        else:
            messagebox.showerror("Error", "No s'ha pogut registrar")
    except Exception as e:
        messagebox.showerror("Error", str(e))


ventana = tk.Tk()
ventana.title("Inici de sesió")
ventana.geometry("350x300")

titul = tk.Label(ventana, text="INICIAR SESIÓ", font=("Arial", 18))
titul.pack(pady=20)

entrada_usuari = tk.Entry(ventana)
entrada_usuari.pack(pady=5)
entrada_usuari.insert(0, "Usuari")

entrada_contrasenya = tk.Entry(ventana, show="*")
entrada_contrasenya.pack(pady=5)

boto_login = tk.Button(ventana, text="Inicia sesió", command=login)
boto_login.pack(pady=10)

boto_registre = tk.Button(ventana, text="Registrarse", command=registro)
boto_registre.pack(pady=5)

ventana.mainloop()