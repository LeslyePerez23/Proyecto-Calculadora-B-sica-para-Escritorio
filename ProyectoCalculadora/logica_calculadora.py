class CalculadoraLogica:
    def __init__(self):
        self.operandoActual = "0"
        self.operandoAnterior = None
        self.operacionPendiente = None

    def ingresarDigito(self, digito):
        if digito == "." and "." in self.operandoActual:
            return
        if self.operandoActual == "0" or self.operandoActual == "Error":
             self.operandoActual = digito
        else:
            self.operandoActual += digito
            
    def seleccionarOperacion(self, operador):
        if self.operandoActual == "Error": return
        if self.operacionPendiente is not None:
            self.calcular()
            if self.operandoActual == "Error": return
        self.operacionPendiente = operador
        self.operandoAnterior = float(self.operandoActual)
        self.operandoActual = "0"

    def calcular(self):
        if self.operacionPendiente is None or self.operandoAnterior is None:
            return
        segundo_operando = float(self.operandoActual)
        resultado = 0
        if self.operacionPendiente == "+":
            resultado = self.operandoAnterior + segundo_operando
        elif self.operacionPendiente == "-":
            resultado = self.operandoAnterior - segundo_operando
        elif self.operacionPendiente == "*":
            resultado = self.operandoAnterior * segundo_operando
        elif self.operacionPendiente == "/":
            if segundo_operando == 0:
                self.limpiarTodo_CA()
                self.operandoActual = "Error"
                return
            resultado = self.operandoAnterior / segundo_operando

        # --- LÍNEA CORREGIDA PARA RF-006 ---
        # Redondea a un MÁXIMO de 2 decimales y elimina el ".0" en enteros.
        resultado_formateado = round(resultado, 2)
        if resultado_formateado == int(resultado_formateado):
            self.operandoActual = str(int(resultado_formateado))
        else:
            self.operandoActual = str(resultado_formateado)

        self.operandoAnterior = None
        self.operacionPendiente = None
        
    def limpiarEntrada_C(self):
        self.operandoActual = "0"
        
    def limpiarTodo_CA(self):
        self.operandoActual = "0"
        self.operandoAnterior = None
        self.operacionPendiente = None