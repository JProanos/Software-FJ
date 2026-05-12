# utils/logger.py
# Manejo de registro de eventos y errores

import logging
import os
from datetime import datetime

# Crear directorio de logs si no existe
os.makedirs("logs", exist_ok=True)

# Configuración del logger
logging.basicConfig(
    filename='logs/sistema.log',
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

def log_evento(mensaje: str, nivel: str = "info"):
    """
    Registra un evento en el archivo de logs.
    
    Parámetros:
    - mensaje: texto a registrar
    - nivel: "info", "warning", "error", "critical"
    """
    if nivel.lower() == "info":
        logging.info(mensaje)
    elif nivel.lower() == "warning":
        logging.warning(mensaje)
    elif nivel.lower() == "error":
        logging.error(mensaje)
    elif nivel.lower() == "critical":
        logging.critical(mensaje)
    else:
        logging.info(mensaje)