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

class SistemaVoz:
    def _init_(self):
        self.volumen = 50
        self.idioma = "Español"
    
    def hablar(self, mensaje):
        return f"Robot dice: {mensaje} (vol {self.volumen})"
class Ruedas:
    def _init_(self):
        self.cantidad = 4
        self.velocidad = 0
    def mover(self, vel):
        self.velocidad = vel
        return f"Moviéndose a {vel} km/h con {self.cantidad} ruedas"
class Pantalla:
    def _init_(self, pulgadas=10):
        self.pulgadas = pulgadas
        self.encendida = False
    def encender(self):
        self.encendida = True
        return f"Pantalla de {self.pulgadas}' encendida"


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
    
    def estado_robot(self):
        return f"""
Estado del robot
Nombre: {self.nombre}
Modelo: {self.modelo}
Estado: {self.estado}
Batería: {self.bateria.carga_actual}%
Pantalla: {'Conectada' if self.pantalla else 'No conectada'}
Control: {'Conectado' if self.control_remoto and self.control_remoto.conectado else 'Desconectado'}
"""

class RobotAsistente(Robot):
    def _init_(self, nombre, modelo):
        super()._init_(nombre, modelo)
        self.tanque_agua = 100
        self.modo_patrulla = False
    
    def limpiar(self):
        if self.estado == "Encendido" and self.tanque_agua > 0 and self.bateria.usar_bateria(15):
            self.tanque_agua -= 20
            return f"{self.nombre} está limpiando. Agua restante: {self.tanque_agua}%"
        return "No puedo limpiar (sin batería, apagado o sin agua)"
    
    def patrullar(self):
        if self.estado == "Encendido" and self.bateria.usar_bateria(10):
            self.modo_patrulla = True
            return f"{self.nombre} patrullando el área"
        return "No puedo patrullar"

