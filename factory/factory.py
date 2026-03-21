from strategies.strategies import ImageStrategy, VideoStrategy, CarouselStrategy
from typing import Optional

class StrategyFactory:
    STRATEGY_MAP = {
        '.jpg': ImageStrategy,
        '.jpeg': ImageStrategy,
        '.png': ImageStrategy,
        '.mp4': VideoStrategy,
        '.avi': VideoStrategy,
        '.mov': VideoStrategy,
    }
    
    @staticmethod
    def get_strategy(file_path: str) -> Optional[object]:
        extension = file_path.lower().split('.')[-1]
        extension = f".{extension}"
        strategy_class = StrategyFactory.STRATEGY_MAP.get(extension)
        
        if strategy_class:
            print(f"Estrategia seleccionada para {extension}: {strategy_class.__name__}")
            return strategy_class()
        else:
            print(f"Error: Extensión {extension} no soportada")
            return None