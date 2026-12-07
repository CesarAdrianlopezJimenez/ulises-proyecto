import tkinter as tk
from tkinter import messagebox
import subprocess
import os
import sys

# Configurar la ruta para que encuentre los archivos en la misma carpeta
directorio_actual = os.path.dirname(os.path.abspath(sys.argv[0]))

def descargar_mp3():
    url = entrada_url.get()
    if not url:
        messagebox.showwarning("Error", "Por favor, ingresa una URL válida.")
        return
    
    messagebox.showinfo("Procesando", "Descargando y convirtiendo a MP3... Esto puede tardar un poco.")
    
    # Usamos yt-dlp de Windows
    comando = f'yt-dlp.exe -x --audio-format mp3 -o "%(title)s.%(ext)s" {url}'
    
    try:
        subprocess.run(comando, shell=True, check=True, cwd=directorio_actual)
        messagebox.showinfo("Éxito", "¡Música descargada en la carpeta DragonCatcherMP3!")
    except Exception as e:
        messagebox.showerror("Error", f"Hubo un problema: {e}")

# Crear la ventana
ventana = tk.Tk()
ventana.title("8 (DragonCatcher MP3 - University Project)")
ventana.geometry("500x250")
ventana.configure(bg="#2c3e50")

titulo = tk.Label(ventana, text="🐉 DragonCatcher MP3", font=("Arial", 16, "bold"), fg="white", bg="#2c3e50")
titulo.pack(pady=10)

etiqueta = tk.Label(ventana, text="Pega la URL del video aquí:", fg="white", bg="#2c3e50")
etiqueta.pack(pady=5)

entrada_url = tk.Entry(ventana, width=50, font=("Arial", 12))
entrada_url.pack(pady=5)

boton = tk.Button(ventana, text="Descargar y Convertir a MP3", command=descargar_mp3, bg="#e74c3c", fg="white", font=("Arial", 12, "bold"))
boton.pack(pady=20)

ventana.mainloop()