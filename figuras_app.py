import math
import tkinter as tk
from tkinter import messagebox, ttk
from typing import Optional


# --- CLASE BASE: FiguraGeometrica ---
class FiguraGeometrica:
    """Clase base que modela una figura geometrica con volumen y superficie."""

    def __init__(self) -> None:
        self.volumen: float = 0.0
        self.superficie: float = 0.0

    def calcular_volumen(self) -> float:
        """Calcula el volumen de la figura geometrica."""
        raise NotImplementedError("Subclase debe implementar calcular_volumen")

    def calcular_superficie(self) -> float:
        """Calcula la superficie de la figura geometrica."""
        raise NotImplementedError(
            "Subclase debe implementar calcular_superficie"
        )


# --- SUBCLASES DE FIGURAS GEOMETRICAS ---
class Cilindro(FiguraGeometrica):
    """Modela un cilindro a partir de su radio y altura."""

    def __init__(self, radio: float, altura: float) -> None:
        super().__init__()
        self.radio: float = radio
        self.altura: float = altura
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self) -> float:
        return math.pi * (self.radio ** 2) * self.altura

    def calcular_superficie(self) -> float:
        area_lateral = 2.0 * math.pi * self.radio * self.altura
        area_bases = 2.0 * math.pi * (self.radio ** 2)
        return area_lateral + area_bases


class Esfera(FiguraGeometrica):
    """Modela una esfera a partir de su radio."""

    def __init__(self, radio: float) -> None:
        super().__init__()
        self.radio: float = radio
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self) -> float:
        return (4.0 / 3.0) * math.pi * (self.radio ** 3)

    def calcular_superficie(self) -> float:
        return 4.0 * math.pi * (self.radio ** 2)


class Piramide(FiguraGeometrica):
    """Modela una piramide de base cuadrada a partir de base, altura y apotema."""

    def __init__(self, base: float, altura: float, apotema: float) -> None:
        super().__init__()
        self.base: float = base
        self.altura: float = altura
        self.apotema: float = apotema
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self) -> float:
        return ((self.base ** 2) * self.altura) / 3.0

    def calcular_superficie(self) -> float:
        area_base = self.base ** 2
        area_lateral = 2.0 * self.base * self.apotema
        return area_base + area_lateral


class Cubo(FiguraGeometrica):
    """Modela un cubo a partir de la longitud de su lado (Ejercicio propuesto)."""

    def __init__(self, lado: float) -> None:
        super().__init__()
        self.lado: float = lado
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self) -> float:
        return self.lado ** 3

    def calcular_superficie(self) -> float:
        return 6.0 * (self.lado ** 2)


class Prisma(FiguraGeometrica):
    """Modela un prisma rectangular (Ejercicio propuesto)."""

    def __init__(
        self, base: float, profundidad: float, altura: float
    ) -> None:
        super().__init__()
        self.base: float = base
        self.profundidad: float = profundidad
        self.altura: float = altura
        self.volumen = self.calcular_volumen()
        self.superficie = self.calcular_superficie()

    def calcular_volumen(self) -> float:
        return self.base * self.profundidad * self.altura

    def calcular_superficie(self) -> float:
        return 2.0 * (
            (self.base * self.profundidad)
            + (self.base * self.altura)
            + (self.profundidad * self.altura)
        )


# --- VENTANA SECUNDARIA PARA CADA FIGURA ---
class VentanaFigura(tk.Toplevel):
    """Ventana grafica para ingresar datos, visualizar imagen y calcular."""

    def __init__(self, master: tk.Tk, tipo_figura: str) -> None:
        super().__init__(master)
        self.tipo_figura: str = tipo_figura
        self.title(f"Calculo de {self.tipo_figura}")
        self.geometry("460x390")
        self.resizable(False, False)
        self.transient(master)
        self.grab_set()

        self.campos: dict[str, ttk.Entry] = {}
        self.figura_actual: Optional[FiguraGeometrica] = None

        self.contenedor = ttk.Frame(self, padding=20)
        self.contenedor.pack(fill="both", expand=True)

        self.canvas_imagen = tk.Canvas(
            self.contenedor,
            width=160,
            height=160,
            bg="#ffffff",
            highlightthickness=1,
            highlightbackground="#b0b0b0",
        )
        self.lbl_volumen = ttk.Label(
            self.contenedor,
            text="Volumen (cm3): ",
            style="Result.TLabel",
        )
        self.lbl_superficie = ttk.Label(
            self.contenedor,
            text="Superficie (cm2): ",
            style="Result.TLabel",
        )

        self.inicio()

    def _obtener_nombres_campos(self) -> list[str]:
        """Retorna las etiquetas de entrada segun la figura seleccionada."""
        configuracion: dict[str, list[str]] = {
            "Cilindro": ["Radio (cms):", "Altura (cms):"],
            "Esfera": ["Radio (cms):"],
            "Piramide": ["Base (cms):", "Altura (cms):", "Apotema (cms):"],
            "Cubo": ["Lado (cms):"],
            "Prisma": ["Base (cms):", "Profundidad (cms):", "Altura (cms):"],
        }
        return configuracion.get(self.tipo_figura, [])

    def inicio(self) -> None:
        """Construye los controles, la imagen de la figura y los resultados."""
        ttk.Label(
            self.contenedor,
            text=f"Figura: {self.tipo_figura}",
            style="Title.TLabel",
        ).grid(row=0, column=0, columnspan=2, pady=(0, 15))

        frame_form = ttk.Frame(self.contenedor)
        frame_form.grid(row=1, column=0, sticky="n", padx=(0, 15))

        etiquetas = self._obtener_nombres_campos()
        for fila, etiqueta in enumerate(etiquetas):
            ttk.Label(frame_form, text=etiqueta).grid(
                row=fila, column=0, padx=5, pady=6, sticky="w"
            )
            entrada = ttk.Entry(frame_form, width=15)
            entrada.grid(row=fila, column=1, padx=5, pady=6)
            self.campos[etiqueta] = entrada

        # Lienzo con la imagen grafica correspondiente a cada figura
        self.canvas_imagen.grid(row=1, column=1, sticky="n", padx=(10, 0))
        self.dibujar_figura()

        frame_botones = ttk.Frame(self.contenedor)
        frame_botones.grid(row=2, column=0, columnspan=2, pady=18)

        ttk.Button(
            frame_botones,
            text="Calcular",
            command=self.calcular,
            width=13,
        ).pack(side="left", padx=8)

        ttk.Button(
            frame_botones,
            text="Limpiar",
            command=self.limpiar,
            width=13,
        ).pack(side="left", padx=8)

        ttk.Button(
            frame_botones,
            text="Cerrar",
            command=self.destroy,
            width=13,
        ).pack(side="left", padx=8)

        separador = ttk.Separator(self.contenedor, orient="horizontal")
        separador.grid(
            row=3, column=0, columnspan=2, sticky="ew", pady=(0, 12)
        )

        self.lbl_volumen.grid(
            row=4, column=0, columnspan=2, padx=5, pady=4, sticky="w"
        )
        self.lbl_superficie.grid(
            row=5, column=0, columnspan=2, padx=5, pady=4, sticky="w"
        )

        if etiquetas:
            self.campos[etiquetas[0]].focus_set()

    def dibujar_figura(self) -> None:
        """Dibuja la representacion geometrica correspondiente a la figura."""
        c = self.canvas_imagen
        c.delete("all")

        if self.tipo_figura == "Cilindro":
            c.create_oval(45, 22, 115, 44, outline="#1f4e78", width=2)
            c.create_line(45, 33, 45, 122, fill="#1f4e78", width=2)
            c.create_line(115, 33, 115, 122, fill="#1f4e78", width=2)
            c.create_arc(
                45, 111, 115, 133, start=180, extent=180, style="arc",
                outline="#1f4e78", width=2
            )
            c.create_arc(
                45, 111, 115, 133, start=0, extent=180, style="arc",
                outline="#1f4e78", width=1, dash=(3, 2)
            )
            c.create_line(80, 33, 115, 33, fill="#c00000", width=1)
            c.create_text(97, 25, text="r", fill="#c00000", font=("Arial", 9, "bold"))
            c.create_text(127, 78, text="h", fill="#1f4e78", font=("Arial", 9, "bold"))

        elif self.tipo_figura == "Esfera":
            c.create_oval(30, 30, 130, 130, outline="#1f4e78", width=2)
            c.create_arc(
                30, 68, 130, 92, start=180, extent=180, style="arc",
                outline="#1f4e78", width=1
            )
            c.create_arc(
                30, 68, 130, 92, start=0, extent=180, style="arc",
                outline="#1f4e78", width=1, dash=(3, 2)
            )
            c.create_oval(78, 78, 82, 82, fill="#c00000", outline="#c00000")
            c.create_line(80, 80, 130, 80, fill="#c00000", width=2)
            c.create_text(105, 70, text="r", fill="#c00000", font=("Arial", 9, "bold"))

        elif self.tipo_figura == "Piramide":
            c.create_polygon(
                35, 125, 105, 125, 130, 102, 60, 102,
                outline="#1f4e78", fill="", width=2
            )
            c.create_line(82, 28, 35, 125, fill="#1f4e78", width=2)
            c.create_line(82, 28, 105, 125, fill="#1f4e78", width=2)
            c.create_line(82, 28, 130, 102, fill="#1f4e78", width=2)
            c.create_line(82, 28, 60, 102, fill="#1f4e78", width=1, dash=(3, 2))
            c.create_line(82, 28, 82, 113, fill="#c00000", width=1, dash=(3, 2))
            c.create_text(74, 75, text="h", fill="#c00000", font=("Arial", 9, "bold"))
            c.create_text(70, 136, text="b", fill="#1f4e78", font=("Arial", 9, "bold"))

        elif self.tipo_figura == "Cubo":
            c.create_rectangle(38, 52, 102, 116, outline="#1f4e78", width=2)
            c.create_rectangle(62, 32, 126, 96, outline="#1f4e78", width=2)
            c.create_line(38, 52, 62, 32, fill="#1f4e78", width=2)
            c.create_line(102, 52, 126, 32, fill="#1f4e78", width=2)
            c.create_line(38, 116, 62, 96, fill="#1f4e78", width=2)
            c.create_line(102, 116, 126, 96, fill="#1f4e78", width=2)
            c.create_text(70, 128, text="l", fill="#c00000", font=("Arial", 9, "bold"))

        elif self.tipo_figura == "Prisma":
            c.create_rectangle(35, 58, 95, 126, outline="#1f4e78", width=2)
            c.create_rectangle(63, 34, 123, 102, outline="#1f4e78", width=2)
            c.create_line(35, 58, 63, 34, fill="#1f4e78", width=2)
            c.create_line(95, 58, 123, 34, fill="#1f4e78", width=2)
            c.create_line(35, 126, 63, 102, fill="#1f4e78", width=2)
            c.create_line(95, 126, 123, 102, fill="#1f4e78", width=2)
            c.create_text(65, 137, text="b", fill="#c00000", font=("Arial", 9, "bold"))
            c.create_text(133, 68, text="h", fill="#1f4e78", font=("Arial", 9, "bold"))
            c.create_text(115, 120, text="p", fill="#1f4e78", font=("Arial", 9, "bold"))

    def calcular(self) -> None:
        """Valida los datos ingresados, instancia la figura y muestra resultados."""
        valores: list[float] = []

        for etiqueta, entrada in self.campos.items():
            texto = entrada.get().strip()
            if not texto:
                messagebox.showwarning(
                    "Campo obligatorio",
                    f"Debe ingresar un valor para {etiqueta}",
                    parent=self,
                )
                entrada.focus_set()
                return

            try:
                numero = float(texto.replace(",", "."))
                if numero <= 0:
                    messagebox.showerror(
                        "Valor invalido",
                        f"El valor de {etiqueta} debe ser mayor a cero.",
                        parent=self,
                    )
                    entrada.focus_set()
                    return
                valores.append(numero)
            except ValueError:
                messagebox.showerror(
                    "Dato invalido",
                    f"El valor de {etiqueta} debe ser numerico.",
                    parent=self,
                )
                entrada.focus_set()
                return

        if self.tipo_figura == "Cilindro":
            self.figura_actual = Cilindro(valores[0], valores[1])
        elif self.tipo_figura == "Esfera":
            self.figura_actual = Esfera(valores[0])
        elif self.tipo_figura == "Piramide":
            self.figura_actual = Piramide(valores[0], valores[1], valores[2])
        elif self.tipo_figura == "Cubo":
            self.figura_actual = Cubo(valores[0])
        elif self.tipo_figura == "Prisma":
            self.figura_actual = Prisma(valores[0], valores[1], valores[2])

        if self.figura_actual is not None:
            self.lbl_volumen.config(
                text=f"Volumen (cm3): {self.figura_actual.volumen:.2f}"
            )
            self.lbl_superficie.config(
                text=f"Superficie (cm2): {self.figura_actual.superficie:.2f}"
            )

    def limpiar(self) -> None:
        """Limpia los campos y reinicia los resultados."""
        for entrada in self.campos.values():
            entrada.delete(0, tk.END)

        self.figura_actual = None
        self.lbl_volumen.config(text="Volumen (cm3): ")
        self.lbl_superficie.config(text="Superficie (cm2): ")

        primer_campo = next(iter(self.campos.values()), None)
        if primer_campo is not None:
            primer_campo.focus_set()


# --- VENTANA PRINCIPAL ---
class VentanaPrincipal:
    """Ventana principal para seleccionar la figura geometrica a calcular."""

    def __init__(self, root: tk.Tk) -> None:
        self.root: tk.Tk = root
        self.root.title("Figuras Geometricas")
        self.root.geometry("460x260")
        self.root.resizable(False, False)

        self._configurar_estilos()

        self.contenedor = ttk.Frame(self.root, padding=20)
        self.contenedor.pack(fill="both", expand=True)

        self.inicio()

    def _configurar_estilos(self) -> None:
        """Configura el tema visual global."""
        style = ttk.Style()
        style.theme_use("clam")
        style.configure("TLabel", font=("Arial", 10))
        style.configure("Title.TLabel", font=("Arial", 13, "bold"))
        style.configure("Result.TLabel", font=("Arial", 10, "bold"))
        style.configure("TButton", font=("Arial", 10, "bold"))

    def inicio(self) -> None:
        """Construye los botones de seleccion para cada figura geometrica."""
        ttk.Label(
            self.contenedor,
            text="Calculo de Volumen y Superficie",
            style="Title.TLabel",
        ).pack(pady=(5, 8))

        ttk.Label(
            self.contenedor,
            text="Seleccione una figura geometrica:",
        ).pack(pady=(0, 18))

        frame_fila_1 = ttk.Frame(self.contenedor)
        frame_fila_1.pack(pady=6)

        for figura in ["Cilindro", "Esfera", "Piramide"]:
            ttk.Button(
                frame_fila_1,
                text=figura,
                width=13,
                command=lambda f=figura: self.abrir_figura(f),
            ).pack(side="left", padx=8)

        frame_fila_2 = ttk.Frame(self.contenedor)
        frame_fila_2.pack(pady=6)

        for figura in ["Cubo", "Prisma"]:
            ttk.Button(
                frame_fila_2,
                text=figura,
                width=13,
                command=lambda f=figura: self.abrir_figura(f),
            ).pack(side="left", padx=8)

    def abrir_figura(self, tipo_figura: str) -> None:
        """Abre la ventana modal correspondiente a la figura elegida."""
        VentanaFigura(self.root, tipo_figura)


# --- PUNTO DE ENTRADA PRINCIPAL ---
if __name__ == "__main__":
    root = tk.Tk()
    app = VentanaPrincipal(root)
    root.mainloop()