import os
import tkinter as tk
from tkinter import filedialog, messagebox


class LeerArchivo:
    def leer_contenido(self, ruta_archivo: str) -> str:
        with open(ruta_archivo, mode="r", encoding="utf-8") as archivo:
            return archivo.read()


class VentanaLeerArchivo(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.8 - Lectura de Archivos")
        self.geometry("520x380")
        self.resizable(False, False)
        self.lector = LeerArchivo()

        frame_top = tk.Frame(self, padx=12, pady=10)
        frame_top.pack(fill=tk.X)

        tk.Label(frame_top, text="Ruta:").pack(side=tk.LEFT)
        self.txt_ruta = tk.Entry(frame_top, width=34)
        ruta_defecto = os.path.join(os.path.dirname(os.path.abspath(__file__)), "prueba.txt")
        self.txt_ruta.insert(0, ruta_defecto)
        self.txt_ruta.pack(side=tk.LEFT, padx=5)

        tk.Button(frame_top, text="Seleccionar...", command=self.seleccionar_archivo).pack(side=tk.LEFT, padx=2)
        tk.Button(frame_top, text="Leer Archivo", command=self.leer).pack(side=tk.LEFT, padx=2)

        self.area_contenido = tk.Text(self, height=18, width=60, state=tk.DISABLED, padx=8, pady=8)
        self.area_contenido.pack(padx=12, pady=8)

    def seleccionar_archivo(self):
        ruta = filedialog.askopenfilename(
            title="Seleccionar archivo de texto",
            filetypes=[("Archivos de texto", "*.txt"), ("Todos los archivos", "*.*")]
        )
        if ruta:
            self.txt_ruta.delete(0, tk.END)
            self.txt_ruta.insert(0, ruta)

    def leer(self):
        try:
            contenido = self.lector.leer_contenido(self.txt_ruta.get().strip())
            self.area_contenido.config(state=tk.NORMAL)
            self.area_contenido.delete("1.0", tk.END)
            self.area_contenido.insert(tk.END, contenido)
            self.area_contenido.config(state=tk.DISABLED)
        except OSError as ex:
            messagebox.showerror("Error de E/S", f"No se pudo leer el archivo:\n{ex}")


if __name__ == "__main__":
    app = VentanaLeerArchivo()
    app.mainloop()
