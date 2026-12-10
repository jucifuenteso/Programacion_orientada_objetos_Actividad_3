import math
import tkinter as tk
from tkinter import messagebox, ttk


# --- CLASE MODELO: Notas ---
class Notas:
    """Modela un conjunto de notas de un estudiante y sus calculos estadisticos."""

    def __init__(self, lista_notas: list[float]) -> None:
        self.lista_notas: list[float] = lista_notas

    def calcular_promedio(self) -> float:
        """Calcula el promedio aritmetico de las notas."""
        suma: float = sum(self.lista_notas)
        return suma / len(self.lista_notas)

    def calcular_desviacion(self) -> float:
        """Calcula la desviacion estandar de las notas."""
        promedio: float = self.calcular_promedio()
        suma_cuadrados: float = sum(
            (nota - promedio) ** 2 for nota in self.lista_notas
        )
        return math.sqrt(suma_cuadrados / len(self.lista_notas))

    def calcular_mayor(self) -> float:
        """Obtiene la mayor nota del conjunto."""
        return max(self.lista_notas)

    def calcular_menor(self) -> float:
        """Obtiene la menor nota del conjunto."""
        return min(self.lista_notas)


# --- CLASE VISTA Y CONTROLADOR: VentanaPrincipal ---
class VentanaPrincipal:
    """Interfaz grafica principal para el ingreso y calculo de notas."""

    def __init__(self, root: tk.Tk) -> None:
        self.root: tk.Tk = root
        self.root.title("Notas")
        self.root.geometry("360x430")
        self.root.resizable(False, False)

        self.notas: Notas = Notas([])
        self.campos_notas: list[ttk.Entry] = []

        self._configurar_estilos()

        self.contenedor: ttk.Frame = ttk.Frame(self.root, padding=20)
        self.contenedor.pack(fill="both", expand=True)

        self.lbl_promedio: ttk.Label = ttk.Label(
            self.contenedor, text="Promedio = "
        )
        self.lbl_desviacion: ttk.Label = ttk.Label(
            self.contenedor, text="Desviacion estandar = "
        )
        self.lbl_mayor: ttk.Label = ttk.Label(
            self.contenedor, text="Valor mayor = "
        )
        self.lbl_menor: ttk.Label = ttk.Label(
            self.contenedor, text="Valor menor = "
        )

        self.inicio()

    def _configurar_estilos(self) -> None:
        """Configura el tema visual de la aplicacion."""
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", font=("Arial", 10))
        style.configure("Title.TLabel", font=("Arial", 13, "bold"))
        style.configure("Result.TLabel", font=("Arial", 10, "bold"))
        style.configure("TButton", font=("Arial", 10, "bold"))

    def inicio(self) -> None:
        """Construye y posiciona los componentes graficos de la ventana."""
        ttk.Label(
            self.contenedor,
            text="Registro de Notas",
            style="Title.TLabel",
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        for indice in range(5):
            ttk.Label(
                self.contenedor, text=f"Nota {indice + 1}:"
            ).grid(row=indice + 1, column=0, padx=10, pady=6, sticky="w")

            campo = ttk.Entry(self.contenedor, width=22)
            campo.grid(row=indice + 1, column=1, padx=10, pady=6)
            self.campos_notas.append(campo)

        frame_botones = ttk.Frame(self.contenedor)
        frame_botones.grid(row=6, column=0, columnspan=2, pady=18)

        btn_calcular = ttk.Button(
            frame_botones, text="Calcular", command=self.calcular, width=12
        )
        btn_calcular.pack(side="left", padx=10)

        btn_limpiar = ttk.Button(
            frame_botones, text="Limpiar", command=self.limpiar, width=12
        )
        btn_limpiar.pack(side="left", padx=10)

        separador = ttk.Separator(self.contenedor, orient="horizontal")
        separador.grid(
            row=7, column=0, columnspan=2, sticky="ew", pady=(0, 12)
        )

        self.lbl_promedio.configure(style="Result.TLabel")
        self.lbl_promedio.grid(
            row=8, column=0, columnspan=2, padx=10, pady=4, sticky="w"
        )

        self.lbl_desviacion.configure(style="Result.TLabel")
        self.lbl_desviacion.grid(
            row=9, column=0, columnspan=2, padx=10, pady=4, sticky="w"
        )

        self.lbl_mayor.configure(style="Result.TLabel")
        self.lbl_mayor.grid(
            row=10, column=0, columnspan=2, padx=10, pady=4, sticky="w"
        )

        self.lbl_menor.configure(style="Result.TLabel")
        self.lbl_menor.grid(
            row=11, column=0, columnspan=2, padx=10, pady=4, sticky="w"
        )

    def calcular(self) -> None:
        """Valida las cinco notas, ejecuta los calculos y actualiza la vista."""
        valores_ingresados: list[float] = []

        for indice, campo in enumerate(self.campos_notas, start=1):
            texto: str = campo.get().strip()

            # Validacion de campo obligatorio (Ejercicio propuesto)
            if not texto:
                messagebox.showwarning(
                    "Campo obligatorio",
                    f"Debe ingresar la Nota {indice}. Las cinco notas son obligatorias.",
                )
                campo.focus_set()
                return

            # Validacion de dato numerico (Ejercicio propuesto)
            try:
                valor_nota: float = float(texto.replace(",", "."))
                valores_ingresados.append(valor_nota)
            except ValueError:
                messagebox.showerror(
                    "Dato invalido",
                    f"La Nota {indice} debe ser un valor numerico valido.",
                )
                campo.focus_set()
                return

        self.notas = Notas(valores_ingresados)

        promedio: float = self.notas.calcular_promedio()
        desviacion: float = self.notas.calcular_desviacion()
        mayor: float = self.notas.calcular_mayor()
        menor: float = self.notas.calcular_menor()

        self.lbl_promedio.config(text=f"Promedio = {promedio:.2f}")
        self.lbl_desviacion.config(
            text=f"Desviacion estandar = {desviacion:.2f}"
        )
        self.lbl_mayor.config(text=f"Valor mayor = {mayor:.1f}")
        self.lbl_menor.config(text=f"Valor menor = {menor:.1f}")

    def limpiar(self) -> None:
        """Limpia los campos de entrada y reinicia las etiquetas de resultado."""
        for campo in self.campos_notas:
            campo.delete(0, tk.END)

        self.notas = Notas([])
        self.lbl_promedio.config(text="Promedio = ")
        self.lbl_desviacion.config(text="Desviacion estandar = ")
        self.lbl_mayor.config(text="Valor mayor = ")
        self.lbl_menor.config(text="Valor menor = ")

        if self.campos_notas:
            self.campos_notas[0].focus_set()


# --- PUNTO DE ENTRADA PRINCIPAL ---
if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()