# clases/servicio.py
# Clase abstracta Servicio (ABC)

from abc import ABC, abstractmethod
from .excepciones import ServicioError
from utils.logger import log_evento

class Servicio(ABC):
    """
    Clase abstracta que representa un servicio genérico.
    Define la interfaz que deben implementar todos los servicios.
    """
    
    def __init__(self, nombre: str, precio_base: float):
        self._nombre = nombre
        self._precio_base = self._validar_precio(precio_base)
    
    @abstractmethod
    def calcular_costo(self, duracion: float, **kwargs) -> float:
        """
        Calcula el costo del servicio según la duración y parámetros adicionales.
        Método abstracto que debe ser implementado por las subclases.
        """
        pass
    
    @abstractmethod
    def describir(self) -> str:
        """Devuelve una descripción detallada del servicio."""
        pass
    
    @abstractmethod
    def validar_parametros(self, **kwargs) -> bool:
        """Valida los parámetros específicos del servicio."""
        pass
    
    def _validar_precio(self, precio: float) -> float:
        """Valida que el precio base sea positivo."""
        if precio < 0:
            raise ServicioError("El precio base no puede ser negativo.")
        return precio
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def precio_base(self):
        return self._precio_base
    
    # Método sobrecargado (simulado con parámetros opcionales)
    def calcular_costo_con_impuesto(self, duracion: float, impuesto: float = 0.19) -> float:
        """
        Calcula el costo incluyendo impuesto.
        Este método demuestra sobrecarga mediante parámetros opcionales.
        """
        costo_base = self.calcular_costo(duracion)
        return costo_base * (1 + impuesto)
    
    def calcular_costo_con_descuento(self, duracion: float, descuento: float = 0) -> float:
        """
        Calcula el costo aplicando un descuento.
        Sobrecarga de método (simulado con parámetros opcionales).
        """
        costo_base = self.calcular_costo(duracion)
        if descuento < 0 or descuento > 0.5:
            raise ServicioError("El descuento debe estar entre 0% y 50%.")
        return costo_base * (1 - descuento)