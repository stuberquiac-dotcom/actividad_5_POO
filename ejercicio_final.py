import os
import tkinter as tk
from tkinter import messagebox


class Contacto:
    def __init__(self, nombre: str, numero: int):
        self.nombre = nombre
        self.numero = numero

    def a_linea(self) -> str:
        return f"{self.nombre}!{self.numero}\n"

    def __str__(self) -> str:
        return f"Nombre: {self.nombre} | Número: {self.numero}"


class GestorContactos:
    def __init__(self, nombre_archivo: str = "friendsContact.txt"):
        ruta_base = os.path.dirname(os.path.abspath(__file__))
        self.ruta_archivo = os.path.join(ruta_base, nombre_archivo)
        if not os.path.exists(self.ruta_archivo):
            with open(self.ruta_archivo, "w", encoding="utf-8"):
                pass

    def _leer_todos(self) -> list[Contacto]:
        contactos = []
        if not os.path.exists(self.ruta_archivo):
            return contactos
        with open(self.ruta_archivo, "r", encoding="utf-8") as archivo:
            for linea in archivo:
                linea = linea.strip()
                if "!" in linea:
                    partes = linea.split("!", 1)
                    nombre = partes[0].strip()
                    try:
                        numero = int(partes[1].strip())
                        contactos.append(Contacto(nombre, numero))
                    except ValueError:
                        continue
        return contactos

    def _guardar_todos(self, contactos: list[Contacto]) -> None:
        with open(self.ruta_archivo, "w", encoding="utf-8") as archivo:
            for c in contactos:
                archivo.write(c.a_linea())

    def create(self, nuevo_nombre: str, nuevo_numero: int) -> str:
        contactos = self._leer_todos()
        for c in contactos:
            if c.nombre.lower() == nuevo_nombre.lower() or c.numero == nuevo_numero:
                raise ValueError("El nombre o el número de contacto ya existe.")
        contactos.append(Contacto(nuevo_nombre, nuevo_numero))
        self._guardar_todos(contactos)
        return "Contacto agregado exitosamente."

    def read(self, filtro_nombre: str = "") -> str:
        contactos = self._leer_todos()
        if not contactos:
            return "No hay contactos registrados en friendsContact.txt."

        if filtro_nombre:
            encontrados = [c for c in contactos if c.nombre.lower() == filtro_nombre.lower()]
            if not encontrados:
                raise LookupError(f"No se encontró el contacto '{filtro_nombre}'.")
            return "\n".join(str(c) for c in encontrados)

        return "\n".join(str(c) for c in contactos)

    def update(self, nombre_objetivo: str, nuevo_numero: int) -> str:
        contactos = self._leer_todos()
        actualizado = False
        for c in contactos:
            if c.nombre.lower() == nombre_objetivo.lower():
                c.numero = nuevo_numero
                actualizado = True
                break
        if not actualizado:
            raise LookupError(f"No existe un contacto con el nombre '{nombre_objetivo}'.")
        self._guardar_todos(contactos)
        return f"Contacto '{nombre_objetivo}' actualizado."

    def delete(self, nombre_objetivo: str) -> str:
        contactos = self._leer_todos()
        nuevos_contactos = [c for c in contactos if c.nombre.lower() != nombre_objetivo.lower()]
        if len(nuevos_contactos) == len(contactos):
            raise LookupError(f"No existe un contacto con el nombre '{nombre_objetivo}'.")
        self._guardar_todos(nuevos_contactos)
        return f"Contacto '{nombre_objetivo}' eliminado."


class VentanaCRUD(tk.Tk):
    def __init__(self):
        super().__init__()
        self.title("Actividad 6 - Gestión de Contactos (CRUD)")
        self.geometry("480x400")
        self.resizable(False, False)
        self.gestor = GestorContactos("friendsContact.txt")

        frame_campos = tk.Frame(self, padx=15, pady=12)
        frame_campos.pack(fill=tk.X)

        tk.Label(frame_campos, text="Nombre:").grid(row=0, column=0, sticky="w", pady=5)
        self.txt_nombre = tk.Entry(frame_campos, width=32)
        self.txt_nombre.grid(row=0, column=1, pady=5)

        tk.Label(frame_campos, text="Número:").grid(row=1, column=0, sticky="w", pady=5)
        self.txt_numero = tk.Entry(frame_campos, width=32)
        self.txt_numero.grid(row=1, column=1, pady=5)

        frame_botones = tk.Frame(self, pady=6)
        frame_botones.pack()

        tk.Button(frame_botones, text="Create", width=10, command=self.accion_create).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_botones, text="Read", width=10, command=self.accion_read).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_botones, text="Update", width=10, command=self.accion_update).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_botones, text="Delete", width=10, command=self.accion_delete).pack(side=tk.LEFT, padx=4)
        tk.Button(frame_botones, text="Clear", width=8, command=self.accion_clear).pack(side=tk.LEFT, padx=4)

        self.area_salida = tk.Text(self, height=13, width=54, state=tk.DISABLED, padx=8, pady=8)
        self.area_salida.pack(padx=15, pady=10)

        self.accion_read()

    def _validar_datos(self, requiere_numero: bool = True) -> tuple[str, int | None]:
        nombre = self.txt_nombre.get().strip()
        if not nombre:
            raise ValueError("El campo 'Nombre' es obligatorio.")
        if "!" in nombre:
            raise ValueError("El nombre no puede contener el carácter '!'.")

        if not requiere_numero:
            return nombre, None

        numero_str = self.txt_numero.get().strip()
        if not numero_str:
            raise ValueError("El campo 'Número' es obligatorio.")
        try:
            numero = int(numero_str)
        except ValueError:
            raise ValueError("El campo 'Número' debe contener solo dígitos enteros.")
        return nombre, numero

    def _mostrar_salida(self, texto: str) -> None:
        self.area_salida.config(state=tk.NORMAL)
        self.area_salida.delete("1.0", tk.END)
        self.area_salida.insert(tk.END, texto)
        self.area_salida.config(state=tk.DISABLED)

    def accion_create(self):
        try:
            nombre, numero = self._validar_datos(requiere_numero=True)
            msg = self.gestor.create(nombre, numero)
            messagebox.showinfo("Create", msg)
            self.accion_read()
        except Exception as ex:
            messagebox.showerror("Error en Create", str(ex))

    def accion_read(self):
        try:
            nombre = self.txt_nombre.get().strip()
            resultado = self.gestor.read(nombre)
            self._mostrar_salida(resultado)
        except Exception as ex:
            messagebox.showwarning("Read", str(ex))

    def accion_update(self):
        try:
            nombre, numero = self._validar_datos(requiere_numero=True)
            msg = self.gestor.update(nombre, numero)
            messagebox.showinfo("Update", msg)
            self.accion_read()
        except Exception as ex:
            messagebox.showerror("Error en Update", str(ex))

    def accion_delete(self):
        try:
            nombre, _ = self._validar_datos(requiere_numero=False)
            msg = self.gestor.delete(nombre)
            messagebox.showinfo("Delete", msg)
            self.txt_nombre.delete(0, tk.END)
            self.txt_numero.delete(0, tk.END)
            self.accion_read()
        except Exception as ex:
            messagebox.showerror("Error en Delete", str(ex))

    def accion_clear(self):
        self.txt_nombre.delete(0, tk.END)
        self.txt_numero.delete(0, tk.END)
        self._mostrar_salida(self.gestor.read(""))


if __name__ == "__main__":
    app = VentanaCRUD()
    app.mainloop()