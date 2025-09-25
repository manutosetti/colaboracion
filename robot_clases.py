class Bateria:
    def __init__(self):
        self.capacidad_maxima = 100
        self.carga_actual = 100
    def usar_bateria(self, cantidad):
        if self.carga_actual >= cantidad:
            self.carga_actual -= cantidad
            return True
        return False
    def cargar(self):
        self.carga_actual = 100

#falta sistema voz, ruedas y pantalla


class ControlRemoto:
    def __init__(self, id_control):
        self.id = id_control
        self.conectado = False
    
    def conectar(self):
        self.conectado = True
        return f"Control {self.id} conectado"

class Robot:
    def __init__(self, nombre, modelo):
        self.nombre = nombre
        self.modelo = modelo
        self.estado = "Apagado"
        self.sensores = []
        self.bateria = Bateria()
        self.sistema_voz = SistemaVoz()
        self.ruedas = Ruedas()
        self.pantalla = None
        self.control_remoto = None
    
    def encender(self):
        if self.bateria.usar_bateria(10):
            self.estado = "Encendido"
            return "Robot encendido correctamente"
        return "Batería insuficiente"
    
    def mover(self, velocidad):
        if self.estado == "Encendido" and self.bateria.usar_bateria(5):
            return self.ruedas.mover(velocidad)
        return "Robot apagado o sin batería"
    
    def hablar(self, mensaje):
        if self.estado == "Encendido":
            return self.sistema_voz.hablar(mensaje)
        return "Robot apagado"
    
    def conectar_pantalla(self, pantalla):
        self.pantalla = pantalla
        return pantalla.encender()
    
    def conectar_control(self, control):
        self.control_remoto = control
        return control.conectar()
    
    #falta estado del robot y su clase