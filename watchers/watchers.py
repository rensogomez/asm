# watchers/watchers.py
# Módulo para monitorear carpeta y ejecutar publicaciones

import os
import time
from typing import List, Optional
from factory.factory import StrategyFactory
from utils.utils import move_file

class FolderWatcher:
    def __init__(self, folder: str, connector=None, logger=None):
        """
        Inicializa el watcher de carpeta.
        
        Args:
            folder (str): Ruta de la carpeta a monitorear
            connector: Instancia de FacebookConnector
            logger: Instancia del logger
        """
        self.folder = folder
        self.connector = connector
        self.logger = logger
        self.queue = []
        self.last_published = None
    
    def get_images(self) -> List[str]:
        """Obtiene todas las imágenes de la carpeta."""
        images = os.listdir(self.folder)
        validate_images = []
        for image in images:
            if image.endswith(".jpg") or image.endswith(".png"):
                full_path = os.path.join(self.folder, image)
                validate_images.append(full_path)
        return validate_images

    def monitor(self, destination: str, min_interval_hours: int = 2):
        """Monitorea la carpeta continuamente."""
        while True:
            self._check_and_enqueue()
            self._process_next(destination, min_interval_hours)
            time.sleep(5)
    
    def _check_and_enqueue(self):
        """Verifica nuevas imágenes y las encola."""
        images = self.get_images()
        for image in images:
            if image not in self.queue:
                self.queue.append(image)
                if self.logger:
                    self.logger.info(f"Imagen encolada: {image}")
    
    def _process_next(self, destination: str, min_interval_hours: int):
        """Procesa la siguiente imagen de la cola."""
        if not self.queue:
            return
        
        if not self._can_publish(min_interval_hours):
            return
        
        image_path = self.queue[0]
        strategy = StrategyFactory.get_strategy(image_path)
        
        if not strategy:
            self.queue.pop(0)
            if self.logger:
                self.logger.warning(f"Tipo no soportado: {image_path}")
            return
        
        result = strategy.execute(image_path, self.connector)
        
        if result:
            if move_file(image_path, destination):
                self.queue.pop(0)
                self.last_published = time.time()
                if self.logger:
                    self.logger.info(f"Imagen publicada: {image_path}")
        else:
            if self.logger:
                self.logger.error(f"Error al publicar: {image_path}")
    
    def _can_publish(self, min_interval_hours: int) -> bool:
        """Verifica si se puede publicar según intervalo mínimo."""
        if self.last_published is None:
            return True
        
        elapsed_seconds = time.time() - self.last_published
        min_seconds = min_interval_hours * 3600
        
        return elapsed_seconds >= min_seconds