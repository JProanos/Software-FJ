# clases/cliente.py
# Clase Cliente con encapsulación y validaciones

import re
from .excepciones import DatosInvalidosError
from utils.logger import log_evento

class Cliente:
    """
    Clase que representa un cliente del sistema.
    Encapsula datos personales y valida la información ingresada.
    """
    
    def __init__(self, nombre: str, email: str, telefono: str):
        """
        Constructor de Cliente.
        
        Parámetros:
        - nombre: nombre completo del cliente (mínimo 3 caracteres)
        - email: correo electrónico válido
        - telefono: número de teléfono (solo dígitos, mínimo 7)
        """
        self._nombre = self._validar_nombre(nombre)
        self._email = self._validar_email(email)
        self._telefono = self._validar_telefono(telefono)
        log_evento(f"Cliente creado: {self._nombre} - {self._email}")
    
    @property
    def nombre(self):
        return self._nombre
    
    @property
    def email(self):
        return self._email
    
    @property
    def telefono(self):
        return self._telefono
    
    def _validar_nombre(self, nombre: str) -> str:
        """Valida que el nombre tenga al menos 3 caracteres."""
        if not nombre or len(nombre.strip()) < 3:
            raise DatosInvalidosError("El nombre debe tener al menos 3 caracteres.")
        return nombre.strip().title()
    
    def _validar_email(self, email: str) -> str:
        """Valida el formato del email usando expresión regular."""
        patron = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
        if not re.match(patron, email):
            raise DatosInvalidosError(f"Email inválido: {email}")
        return email.strip().lower()
    
    def _validar_telefono(self, telefono: str) -> str:
        """Valida que el teléfono contenga solo dígitos y tenga longitud adecuada."""
        if not telefono:
            raise DatosInvalidosError("El teléfono no puede estar vacío.")
        if not telefono.isdigit():
            raise DatosInvalidosError("El teléfono solo debe contener dígitos.")
        if len(telefono) < 7:
            raise DatosInvalidosError("El teléfono debe tener al menos 7 dígitos.")
        return telefono
    
    def __str__(self):
        return f"Cliente: {self.nombre} | Email: {self.email} | Tel: {self.telefono}"