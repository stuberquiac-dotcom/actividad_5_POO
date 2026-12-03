import tkinter as tk
from tkinter import messagebox


class Vendedor:
    def __init__(self, nombre: str, apellidos: str):
        self.nombre = nombre
        self.apellidos = apellidos
        self.edad = 0

    def verificar_edad(self, edad: int) -> None:
        if edad < 18:
            raise ValueError("El vendedor debe ser mayor de 18 años.")
        if 0 <= edad < 120:
            self.edad = edad
        else:
            raise ValueError("La edad no puede ser negativa ni mayor a 120.")

    def imprimir(self) -> str:
        return (
            f"Nombre del vendedor = {self.nombre}\n"
            f"Apellidos del vendedor = {self.apellidos}\n"
            f"Edad del vendedor = {self.edad}"
        )


class VentanaVendedor(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.5 - Lanzamiento de Excepciones (Vendedor)")
        self.geometry("430x320")
        self.resizable(False, False)

        frame_form = tk.Frame(self, padx=15, pady=12)
        frame_form.pack(fill=tk.X)

        tk.Label(frame_form, text="Nombre:").grid(row=0, column=0, sticky="w", pady=4)
        self.txt_nombre = tk.Entry(frame_form, width=28)
        self.txt_nombre.grid(row=0, column=1, pady=4)

        tk.Label(frame_form, text="Apellidos:").grid(row=1, column=0, sticky="w", pady=4)
        self.txt_apellidos = tk.Entry(frame_form, width=28)
        self.txt_apellidos.grid(row=1, column=1, pady=4)

        tk.Label(frame_form, text="Edad:").grid(row=2, column=0, sticky="w", pady=4)
        self.txt_edad = tk.Entry(frame_form, width=28)
        self.txt_edad.grid(row=2, column=1, pady=4)

        tk.Button(self, text="Registrar Vendedor", width=20, command=self.registrar).pack(pady=5)

        self.area_resultado = tk.Text(self, height=8, width=48, state=tk.DISABLED, padx=8, pady=8)
        self.area_resultado.pack(padx=15, pady=10)

    def registrar(self):
        nombre = self.txt_nombre.get().strip()
        apellidos = self.txt_apellidos.get().strip()
        edad_texto = self.txt_edad.get().strip()

        try:
            if not nombre or not apellidos:
                raise ValueError("El nombre y los apellidos son obligatorios.")
            edad = int(edad_texto)
            vendedor = Vendedor(nombre, apellidos)
            vendedor.verificar_edad(edad)

            self._mostrar_texto(f"Registro exitoso:\n{vendedor.imprimir()}")
        except ValueError as ex:
            messagebox.showwarning("Excepción de Validación", str(ex))
            self._mostrar_texto(f"Error: {ex}")

    def _mostrar_texto(self, texto: str):
        self.area_resultado.config(state=tk.NORMAL)
        self.area_resultado.delete("1.0", tk.END)
        self.area_resultado.insert(tk.END, texto)
        self.area_resultado.config(state=tk.DISABLED)


if __name__ == "__main__":
    app = VentanaVendedor()
    app.mainloop()
