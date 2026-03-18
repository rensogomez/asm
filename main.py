# main.py
# Módulo principal - Orquestador de la aplicación

from config.config import CONFIG
from utils.utils import setup_logging
from watchers.watchers import FolderWatcher
from connectors.connectors import FacebookConnector
from factory.factory import StrategyFactory

def main():
    """
    Función principal que orquesta el flujo de la aplicación.
    
    1. Configura logging
    2. Inicializa componentes (watcher, connector)
    3. Inicia el monitoreo de la carpeta
    """
    
    # Paso 1: Configurar logging
    logger = setup_logging(CONFIG['logs'])
    logger.info("=" * 50)
    logger.info("Aplicación iniciada")
    logger.info(f"Carpeta a monitorear: {CONFIG['fuente']}")
    logger.info(f"Carpeta destino: {CONFIG['destino']}")
    logger.info("=" * 50)
    
    # Paso 2: Inicializar componentes
    watcher = FolderWatcher(CONFIG['fuente'])
    connector = FacebookConnector(CONFIG['facebook_token'], CONFIG['facebook_page_id'])
    factory = StrategyFactory()
    
    logger.info("Componentes inicializados correctamente")
    
    # Paso 3: Iniciar monitoreo
    logger.info("Iniciando monitoreo de carpeta...")
    print("Monitoreo iniciado. Esperando imágenes...")
    
    try:
        # Llamar monitor (loop infinito)
        watcher.monitor()
    
    except KeyboardInterrupt:
        logger.info("Aplicación detenida por usuario (Ctrl+C)")
        print("\nAplicación finalizada.")
    
    except Exception as e:
        logger.error(f"Error crítico: {str(e)}")
        print(f"Error: {str(e)}")


if __name__ == "__main__":
    main()