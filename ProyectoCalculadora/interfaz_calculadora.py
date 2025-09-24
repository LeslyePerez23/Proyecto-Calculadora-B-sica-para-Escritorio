import customtkinter
# PASO 1: Se importa la clase de la lógica desde el otro archivo.
from logica_calculadora import CalculadoraLogica

class CalculadoraInterfaz(customtkinter.CTk):
    """
    Clase para la interfaz gráfica moderna de la calculadora.
    """
    def __init__(self, logica):
        super().__init__()
        
        # La interfaz ahora recibe y guarda el objeto de la lógica.
        self.logica = logica
        self.title("Calculadora")
        self.geometry("380x550")
        self.resizable(False, False)

        # --- Definición de la Guía de Estilos ---
        self.COLOR_FONDO = "#2C2C2C"
        self.COLOR_PANTALLA = "#D8E0D6"
        self.COLOR_BOTONES_NUM = "#B0B0B0"
        self.COLOR_BOTONES_OP = "#F2C9A7"
        self.COLOR_TEXTO = "#000000"
        self.FONT_PRINCIPAL = ("Roboto", 24, "bold")
        self.FONT_PANTALLA = ("Roboto", 48, "bold")

        self.configure(fg_color=self.COLOR_FONDO)

        # --- Configuración de la Cuadrícula (Grid) ---
        self.grid_columnconfigure((0, 1, 2, 3), weight=1)
        self.grid_rowconfigure((1, 2, 3, 4, 5), weight=1)

        # --- Pantalla de Resultados ---
        self.display_var = customtkinter.StringVar(value="0")
        self.display = customtkinter.CTkEntry(
            self,
            textvariable=self.display_var,
            font=self.FONT_PANTALLA,
            fg_color=self.COLOR_PANTALLA,
            text_color=self.COLOR_TEXTO,
            justify="right",
            border_width=0,
            corner_radius=8,
            state="readonly"
        )
        self.display.grid(row=0, column=0, columnspan=4, padx=10, pady=20, sticky="nsew")

        # --- Creación de Botones ---
        button_layout = [
            ("CA", 1, 0), ("C", 1, 1), ("÷", 1, 2), ("×", 1, 3),
            ("7", 2, 0), ("8", 2, 1), ("9", 2, 2), ("-", 2, 3),
            ("4", 3, 0), ("5", 3, 1), ("6", 3, 2), ("+", 3, 3),
            ("1", 4, 0), ("2", 4, 1), ("3", 4, 2),
            ("0", 5, 0), (".", 5, 2), ("=", 4, 3)
        ]

        for (caption, row, col) in button_layout:
            color = self.COLOR_BOTONES_NUM if caption in "0123456789." else self.COLOR_BOTONES_OP
            button = customtkinter.CTkButton(
                self, text=caption, font=self.FONT_PRINCIPAL, fg_color=color,
                text_color=self.COLOR_TEXTO, corner_radius=12, hover_color=self.COLOR_FONDO,
                command=lambda cap=caption: self._on_button_click(cap)
            )
            column_span = 2 if caption == "0" else 1
            row_span = 2 if caption == "=" else 1
            button.grid(row=row, column=col, columnspan=column_span, rowspan=row_span, padx=5, pady=5, sticky="nsew")

    def _on_button_click(self, caption):
        """
        PASO 3: Esta función ahora llama a la función correcta de la lógica
        y luego actualiza la pantalla.
        """
        if caption in "0123456789.":
            self.logica.ingresarDigito(caption)
        elif caption in "+-×÷":
            operador_logico = caption.replace('×', '*').replace('÷', '/')
            self.logica.seleccionarOperacion(operador_logico)
        elif caption == "=":
            self.logica.calcular()
        elif caption == "CA":
            self.logica.limpiarTodo_CA()
        elif caption == "C":
            self.logica.limpiarEntrada_C()
        
        # Paso final: Actualizamos la pantalla con el valor que tiene la lógica.
        self.display_var.set(self.logica.operandoActual)

# --- PASO 2: Bloque Principal para Ejecutar la Aplicación ---
if __name__ == "__main__":
    # Se crea una instancia del "cerebro" lógico.
    logica_de_calculadora = CalculadoraLogica()
    # Se crea la interfaz y se le entrega el cerebro para que lo controle.
    app = CalculadoraInterfaz(logica_de_calculadora)
    # Se inicia la aplicación.
    app.mainloop()
