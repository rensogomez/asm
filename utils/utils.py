# utils/utils.py
# Módulo de utilidades

import logging
import shutil
import os
from typing import bool

def setup_logging(log_path: str) -> logging.Logger:
    """
    Configura el sistema de logging de la aplicación.
    
    Args:
        log_path (str): Ruta donde guardar los logs
    
    Returns:
        logging.Logger: Instancia del logger configurado
    """
    # Crear carpeta de logs si no existe
    os.makedirs(log_path, exist_ok=True)
    
    # Configurar logger
    logger = logging.getLogger('SMAutoPublish')
    logger.setLevel(logging.DEBUG)
    
    # Crear manejador de archivo
    file_handler = logging.FileHandler(f"{log_path}/app.log")
    file_handler.setLevel(logging.DEBUG)
    
    # Crear formato de logs
    formatter = logging.Formatter(
        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
    )
    file_handler.setFormatter(formatter)
    
    # Agregar manejador al logger
    logger.addHandler(file_handler)
    
    return logger


def move_file(source: str, destination: str) -> bool:
    """
    Mueve un archivo de una ubicación a otra.
    
    Args:
        source (str): Ruta del archivo origen
        destination (str): Ruta de destino
    
    Returns:
        bool: True si se movió exitosamente, False si falló
    """
    try:
        # Crear carpeta destino si no existe
        os.makedirs(destination, exist_ok=True)
        
        # Obtener nombre del archivo
        file_name = os.path.basename(source)
        
        # Mover archivo
        shutil.move(source, os.path.join(destination, file_name))
        
        print(f"Archivo movido: {source} -> {destination}")
        return True
    
    except FileNotFoundError:
        print(f"Error: Archivo no encontrado en {source}")
        return False
    except Exception as e:
        print(f"Error al mover archivo: {str(e)}")
        return False