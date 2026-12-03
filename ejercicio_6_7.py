import tkinter as tk
from tkinter import messagebox


class Programador:
    def __init__(self, nombre: str, apellidos: str):
        self.nombre = nombre
        self.apellidos = apellidos

    def __str__(self) -> str:
        return f"{self.nombre} {self.apellidos}"


class EquipoMaratonProgramacion:
    def __init__(self, nombre_equipo: str, universidad: str, lenguaje_programacion: str):
        self.nombre_equipo = nombre_equipo
        self.universidad = universidad
        self.lenguaje_programacion = lenguaje_programacion
        self.programadores: list[Programador] = []
        self.capacidad_maxima = 3

    def esta_lleno(self) -> bool:
        return len(self.programadores) == self.capacidad_maxima

    def anadir(self, programador: Programador) -> None:
        if self.esta_lleno():
            raise Exception("El equipo está completo. No se pudo agregar programador.")
        self.programadores.append(programador)

    @staticmethod
    def validar_campo(campo: str) -> None:
        if campo is None or not campo.strip():
            raise ValueError("El campo no puede estar vacío.")
        if any(char.isdigit() for char in campo):
            raise ValueError("El campo no puede contener dígitos.")
        if len(campo.strip()) > 20:
            raise ValueError("La longitud no debe ser superior a 20 caracteres.")


class VentanaMaraton(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.7 - Validación de Campos (Maratón)")
        self.geometry("480x450")
        self.resizable(False, False)
        self.equipo = None

        frame_top = tk.Frame(self, padx=15, pady=10)
        frame_top.pack(fill=tk.X)

        tk.Label(frame_top, text="Nombre del Equipo:").grid(row=0, column=0, sticky="w", pady=3)
        self.txt_equipo = tk.Entry(frame_top, width=28)
        self.txt_equipo.grid(row=0, column=1, pady=3)

        tk.Label(frame_top, text="Universidad:").grid(row=1, column=0, sticky="w", pady=3)
        self.txt_universidad = tk.Entry(frame_top, width=28)
        self.txt_universidad.grid(row=1, column=1, pady=3)

        tk.Label(frame_top, text="Lenguaje Programación:").grid(row=2, column=0, sticky="w", pady=3)
        self.txt_lenguaje = tk.Entry(frame_top, width=28)
        self.txt_lenguaje.grid(row=2, column=1, pady=3)

        tk.Button(frame_top, text="1. Crear Equipo", width=22, command=self.crear_equipo).grid(row=3, column=1, pady=6)

        tk.Label(frame_top, text="Nombre Programador:").grid(row=4, column=0, sticky="w", pady=3)
        self.txt_nombre_prog = tk.Entry(frame_top, width=28)
        self.txt_nombre_prog.grid(row=4, column=1, pady=3)

        tk.Label(frame_top, text="Apellidos Programador:").grid(row=5, column=0, sticky="w", pady=3)
        self.txt_apellidos_prog = tk.Entry(frame_top, width=28)
        self.txt_apellidos_prog.grid(row=5, column=1, pady=3)

        tk.Button(self, text="2. Añadir Programador (Máx 3)", width=28, command=self.agregar_programador).pack(pady=4)

        self.area_equipo = tk.Text(self, height=10, width=54, state=tk.DISABLED, padx=8, pady=8)
        self.area_equipo.pack(padx=15, pady=8)

    def crear_equipo(self):
        try:
            nombre_eq = self.txt_equipo.get()
            univ = self.txt_universidad.get()
            leng = self.txt_lenguaje.get()

            EquipoMaratonProgramacion.validar_campo(nombre_eq)
            EquipoMaratonProgramacion.validar_campo(univ)
            EquipoMaratonProgramacion.validar_campo(leng)

            self.equipo = EquipoMaratonProgramacion(nombre_eq.strip(), univ.strip(), leng.strip())
            self.area_equipo.config(state=tk.NORMAL)
            self.area_equipo.delete("1.0", tk.END)
            self.area_equipo.insert(
                tk.END,
                f"Equipo creado: {self.equipo.nombre_equipo} | Univ: {self.equipo.universidad} | "
                f"Lenguaje: {self.equipo.lenguaje_programacion}\nIntegrantes:\n"
            )
            self.area_equipo.config(state=tk.DISABLED)
        except Exception as ex:
            messagebox.showerror("Error de Validación", str(ex))

    def agregar_programador(self):
        if self.equipo is None:
            messagebox.showwarning("Aviso", "Primero debe crear el equipo.")
            return
        try:
            nom = self.txt_nombre_prog.get()
            ape = self.txt_apellidos_prog.get()

            EquipoMaratonProgramacion.validar_campo(nom)
            EquipoMaratonProgramacion.validar_campo(ape)

            prog = Programador(nom.strip(), ape.strip())
            self.equipo.anadir(prog)

            self.area_equipo.config(state=tk.NORMAL)
            self.area_equipo.insert(tk.END, f"- {prog}\n")
            self.area_equipo.config(state=tk.DISABLED)

            self.txt_nombre_prog.delete(0, tk.END)
            self.txt_apellidos_prog.delete(0, tk.END)
        except Exception as ex:
            messagebox.showerror("Error", str(ex))


if __name__ == "__main__":
    app = VentanaMaraton()
    app.mainloop()
