from abc import ABC, abstractmethod
from typing import Optional

class Strategy(ABC):
    @abstractmethod
    def execute(self, file_path: str, connector) -> Optional[dict]:
        pass

class ImageStrategy(Strategy):
    def execute(self, file_path: str, connector) -> Optional[dict]:
        print(f"Ejecutando estrategia de imagen: {file_path}")
        result = connector.publish_image(file_path, caption="Publicación automática")
        return result

class VideoStrategy(Strategy):
    def execute(self, file_path: str, connector) -> Optional[dict]:
        print(f"Ejecutando estrategia de video: {file_path}")
        return None

class CarouselStrategy(Strategy):
    def execute(self, file_path: str, connector) -> Optional[dict]:
        print(f"Ejecutando estrategia de carrusel: {file_path}")
        return None