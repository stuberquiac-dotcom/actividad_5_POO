import tkinter as tk
from tkinter import messagebox


class PruebaExcepciones:
    def ejecutar_primer_bloque(self, numerador: float, denominador: float) -> str:
        resultado = []
        try:
            resultado.append("Ingresando al primer try")
            if denominador == 0:
                raise ZeroDivisionError("División por cero")
            cociente = numerador / denominador
            resultado.append(f"Resultado: {cociente}")
            resultado.append("Después de la división")
        except ZeroDivisionError:
            resultado.append("Excepción: División por cero")
        finally:
            resultado.append("Ingresando al primer finally")
        return "\n".join(resultado)

    def ejecutar_segundo_bloque(self, texto: str) -> str:
        resultado = []
        try:
            resultado.append("Ingresando al segundo try")
            objeto = None if not texto.strip() else texto
            resultado.append(f"Texto en mayúsculas: {objeto.upper()}")
        except AttributeError:
            resultado.append("Excepción: Referencia nula (AttributeError / NoneType)")
        finally:
            resultado.append("Ingresando al segundo finally")
        return "\n".join(resultado)


class VentanaExcepciones(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Ejercicio 6.4 - Manejo de Excepciones")
        self.geometry("460x380")
        self.resizable(False, False)
        self.logica = PruebaExcepciones()

        frame_entrada = tk.Frame(self, padx=15, pady=10)
        frame_entrada.pack(fill=tk.X)

        tk.Label(frame_entrada, text="Numerador:").grid(row=0, column=0, sticky="w", pady=4)
        self.txt_numerador = tk.Entry(frame_entrada, width=25)
        self.txt_numerador.insert(0, "10000")
        self.txt_numerador.grid(row=0, column=1, pady=4)

        tk.Label(frame_entrada, text="Denominador (0 para error):").grid(row=1, column=0, sticky="w", pady=4)
        self.txt_denominador = tk.Entry(frame_entrada, width=25)
        self.txt_denominador.insert(0, "0")
        self.txt_denominador.grid(row=1, column=1, pady=4)

        tk.Label(frame_entrada, text="Texto (vacío para None):").grid(row=2, column=0, sticky="w", pady=4)
        self.txt_cadena = tk.Entry(frame_entrada, width=25)
        self.txt_cadena.grid(row=2, column=1, pady=4)

        frame_botones = tk.Frame(self, pady=5)
        frame_botones.pack()
        tk.Button(frame_botones, text="Ejecutar Prueba", width=16, command=self.ejecutar).pack(side=tk.LEFT, padx=5)
        tk.Button(frame_botones, text="Limpiar", width=12, command=self.limpiar).pack(side=tk.LEFT, padx=5)

        self.area_salida = tk.Text(self, height=12, width=52, state=tk.DISABLED, padx=8, pady=8)
        self.area_salida.pack(padx=15, pady=10)

    def ejecutar(self):
        try:
            num = float(self.txt_numerador.get())
            den = float(self.txt_denominador.get())
            res1 = self.logica.ejecutar_primer_bloque(num, den)
            res2 = self.logica.ejecutar_segundo_bloque(self.txt_cadena.get())

            self.area_salida.config(state=tk.NORMAL)
            self.area_salida.delete("1.0", tk.END)
            self.area_salida.insert(tk.END, f"{res1}\n\n{res2}")
            self.area_salida.config(state=tk.DISABLED)
        except ValueError:
            messagebox.showerror("Error", "Ingrese valores numéricos válidos.")

    def limpiar(self):
        self.area_salida.config(state=tk.NORMAL)
        self.area_salida.delete("1.0", tk.END)
        self.area_salida.config(state=tk.DISABLED)


if __name__ == "__main__":
    app = VentanaExcepciones()
    app.mainloop()
