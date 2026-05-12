# clases/excepciones.py
# Excepciones personalizadas para el sistema

class ClienteError(Exception):
    """Excepción base para errores relacionados con clientes."""
    pass

class ServicioError(Exception):
    """Excepción base para errores relacionados con servicios."""
    pass

class ReservaError(Exception):
    """Excepción base para errores relacionados con reservas."""
    pass

class DatosInvalidosError(ClienteError):
    """Se lanza cuando los datos del cliente son inválidos."""
    pass

class ServicioNoDisponibleError(ServicioError):
    """Se lanza cuando un servicio solicitado no está disponible."""
    pass

class ReservaInvalidaError(ReservaError):
    """Se lanza cuando una reserva no se puede realizar."""
    pass