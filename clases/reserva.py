# clases/reserva.py
# Clase Reserva que integra Cliente y Servicio

from datetime import datetime
from .excepciones import ReservaInvalidaError
from utils.logger import log_evento

class Reserva:
    """
    Clase que representa una reserva de un servicio por un cliente.
    Maneja estados y validaciones.
    """
    
    ESTADOS = ["pendiente", "confirmada", "cancelada", "completada"]
    
    def __init__(self, cliente, servicio, duracion: float, fecha: datetime = None, **kwargs):
        """
        Constructor de Reserva.
        
        Parámetros:
        - cliente: objeto Cliente
        - servicio: objeto Servicio
        - duracion: horas o días según servicio
        - fecha: fecha de la reserva (por defecto ahora)
        - kwargs: parámetros adicionales para validación del servicio
        """
        self._cliente = cliente
        self._servicio = servicio
        self._duracion = self._validar_duracion(duracion)
        self._fecha = fecha if fecha else datetime.now()
        self._estado = "pendiente"
        self._parametros = kwargs
        
        # Validar parámetros del servicio
        try:
            self._servicio.validar_parametros(**kwargs)
        except Exception as e:
            log_evento(f"Error en validación de reserva: {e}", "error")
            raise ReservaInvalidaError(f"No se puede crear la reserva: {e}")
        
        log_evento(f"Reserva creada: {self} - Estado: {self._estado}")
    
    def _validar_duracion(self, duracion: float) -> float:
        if duracion <= 0:
            raise ReservaInvalidaError("La duración debe ser positiva.")
        if duracion > 720:  # Máximo 30 días / 720 horas
            raise ReservaInvalidaError("La duración no puede exceder 720 horas (30 días).")
        return duracion
    
    def confirmar(self):
        """Confirma la reserva si está pendiente."""
        if self._estado != "pendiente":
            raise ReservaInvalidaError(f"No se puede confirmar una reserva en estado {self._estado}")
        self._estado = "confirmada"
        log_evento(f"Reserva confirmada: {self}")
    
    def cancelar(self):
        """Cancela la reserva."""
        if self._estado == "completada":
            raise ReservaInvalidaError("No se puede cancelar una reserva completada")
        if self._estado == "cancelada":
            raise ReservaInvalidaError("La reserva ya está cancelada")
        self._estado = "cancelada"
        log_evento(f"Reserva cancelada: {self}")
    
    def completar(self):
        """Marca la reserva como completada."""
        if self._estado not in ["confirmada", "pendiente"]:
            raise ReservaInvalidaError(f"No se puede completar una reserva en estado {self._estado}")
        self._estado = "completada"
        log_evento(f"Reserva completada: {self}")
    
    def calcular_costo_total(self, incluir_impuesto: bool = False, descuento: float = 0) -> float:
        """
        Calcula el costo total de la reserva.
        Sobrecarga de método demostrada con parámetros opcionales.
        """
        if incluir_impuesto:
            return self._servicio.calcular_costo_con_impuesto(self._duracion)
        elif descuento > 0:
            return self._servicio.calcular_costo_con_descuento(self._duracion, descuento)
        else:
            return self._servicio.calcular_costo(self._duracion, **self._parametros)
    
    @property
    def estado(self):
        return self._estado
    
    def __str__(self):
        return f"Reserva para {self._cliente.nombre} - Servicio: {self._servicio.nombre} - Duración: {self._duracion} - Estado: {self._estado}"