import math
import tkinter as tk
from tkinter import messagebox


class CalculosNumericos:
    @staticmethod
    def calcular_logaritmo_neperiano(valor: float) -> float:
        if valor <= 0:
            raise ArithmeticError("El valor debe ser un número positivo para calcular el logaritmo.")
        return math.log(valor)

    @staticmethod
    def calcular_raiz_cuadrada(valor: float) -> float:
        if valor < 0:
            raise ArithmeticError("El valor debe ser un número positivo o cero para calcular la raíz cuadrada.")
        return math.sqrt(valor)


class VentanaCalculos(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.6 - Catchs Múltiples")
        self.geometry("400x220")
        self.resizable(False, False)

        frame = tk.Frame(self, padx=20, pady=15)
        frame.pack(fill=tk.BOTH, expand=True)

        tk.Label(frame, text="Valor numérico:").grid(row=0, column=0, sticky="w", pady=6)
        self.txt_valor = tk.Entry(frame, width=22)
        self.txt_valor.grid(row=0, column=1, pady=6)

        tk.Button(frame, text="Calcular", width=14, command=self.calcular).grid(row=1, column=0, pady=10)
        tk.Button(frame, text="Limpiar", width=14, command=self.limpiar).grid(row=1, column=1, pady=10)

        tk.Label(frame, text="Logaritmo neperiano:").grid(row=2, column=0, sticky="w", pady=6)
        self.lbl_logaritmo = tk.Label(frame, text="-", font=("Arial", 10, "bold"))
        self.lbl_logaritmo.grid(row=2, column=1, sticky="w", pady=6)

        tk.Label(frame, text="Raíz cuadrada:").grid(row=3, column=0, sticky="w", pady=6)
        self.lbl_raiz = tk.Label(frame, text="-", font=("Arial", 10, "bold"))
        self.lbl_raiz.grid(row=3, column=1, sticky="w", pady=6)

    def calcular(self):
        try:
            texto = self.txt_valor.get().strip()
            valor = float(texto)
            log_val = CalculosNumericos.calcular_logaritmo_neperiano(valor)
            raiz_val = CalculosNumericos.calcular_raiz_cuadrada(valor)

            self.lbl_logaritmo.config(text=f"{log_val:.4f}")
            self.lbl_raiz.config(text=f"{raiz_val:.4f}")
        except ValueError:
            messagebox.showerror("Error de Entrada", "El valor ingresado debe ser numérico.")
        except ArithmeticError as ex:
            messagebox.showerror("Error Aritmético", str(ex))

    def limpiar(self):
        self.txt_valor.delete(0, tk.END)
        self.lbl_logaritmo.config(text="-")
        self.lbl_raiz.config(text="-")


if __name__ == "__main__":
    app = VentanaCalculos()
    app.mainloop()
