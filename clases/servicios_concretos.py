# clases/servicios_concretos.py
# Implementaciones concretas de Servicio

from .servicio import Servicio
from .excepciones import ServicioNoDisponibleError, ServicioError
from utils.logger import log_evento
import math

class ReservaSalas(Servicio):
    """
    Servicio de reserva de salas.
    Costo por hora: precio_base + costo por capacidad.
    """
    
    def __init__(self, nombre: str, precio_base: float, capacidad_maxima: int):
        super().__init__(nombre, precio_base)
        self._capacidad_maxima = capacidad_maxima
    
    def calcular_costo(self, duracion: float, **kwargs) -> float:
        """
        Calcula costo: precio_base * duración + extra por capacidad.
        """
        if duracion <= 0:
            raise ServicioError("La duración debe ser mayor a 0 horas.")
        # Extra de $2000 por cada 10 personas de capacidad
        extra = (self._capacidad_maxima // 10) * 2000
        return (self.precio_base * duracion) + extra
    
    def describir(self) -> str:
        return f"Reserva de Sala: {self.nombre} | Capacidad: {self._capacidad_maxima} personas | Precio base: ${self.precio_base:,.0f}/hora"
    
    def validar_parametros(self, **kwargs) -> bool:
        """Valida que la capacidad no exceda el límite."""
        personas = kwargs.get('personas', 0)
        if personas > self._capacidad_maxima:
            raise ServicioNoDisponibleError(f"La sala solo admite {self._capacidad_maxima} personas. Solicitadas: {personas}")
        return True

class AlquilerEquipos(Servicio):
    """
    Servicio de alquiler de equipos.
    Costo: precio_base * días + seguro opcional.
    """
    
    def __init__(self, nombre: str, precio_base: float, tipo_equipo: str):
        super().__init__(nombre, precio_base)
        self._tipo_equipo = tipo_equipo
    
    def calcular_costo(self, duracion: float, **kwargs) -> float:
        """
        duración en días.
        """
        if duracion <= 0:
            raise ServicioError("La duración debe ser mayor a 0 días.")
        seguro = kwargs.get('seguro', False)
        costo = self.precio_base * duracion
        if seguro:
            costo += duracion * 5000  # $5000 por día de seguro
        return costo
    
    def describir(self) -> str:
        return f"Alquiler de Equipo: {self.nombre} | Tipo: {self._tipo_equipo} | Precio base: ${self.precio_base:,.0f}/día"
    
    def validar_parametros(self, **kwargs) -> bool:
        """Valida que el equipo esté disponible (simulación)."""
        equipo = kwargs.get('equipo', '')
        if not equipo:
            raise ServicioError("Debe especificar el equipo a alquilar.")
        # Simulación: algunos equipos no disponibles
        equipos_no_disponibles = ['Proyector', 'Microfono']
        if equipo in equipos_no_disponibles:
            raise ServicioNoDisponibleError(f"El equipo {equipo} no está disponible actualmente.")
        return True

class AsesoriaEspecializada(Servicio):
    """
    Servicio de asesorías.
    Costo: precio_base * horas + costo por nivel de experto.
    """
    
    def __init__(self, nombre: str, precio_base: float, nivel_experto: str):
        super().__init__(nombre, precio_base)
        niveles_validos = ['junior', 'senior', 'master']
        if nivel_experto.lower() not in niveles_validos:
            raise ServicioError(f"Nivel de experto inválido. Permitidos: {niveles_validos}")
        self._nivel_experto = nivel_experto.lower()
    
    def calcular_costo(self, duracion: float, **kwargs) -> float:
        """
        duración en horas.
        """
        if duracion <= 0:
            raise ServicioError("La duración debe ser mayor a 0 horas.")
        multiplicador = {'junior': 1.0, 'senior': 1.5, 'master': 2.0}
        return self.precio_base * duracion * multiplicador[self._nivel_experto]
    
    def describir(self) -> str:
        return f"Asesoría {self._nivel_experto.title()}: {self.nombre} | Precio base: ${self.precio_base:,.0f}/hora"
    
    def validar_parametros(self, **kwargs) -> bool:
        """Valida que el tema de asesoría sea válido."""
        tema = kwargs.get('tema', '')
        if not tema or len(tema) < 5:
            raise ServicioError("El tema de asesoría debe tener al menos 5 caracteres.")
        return True