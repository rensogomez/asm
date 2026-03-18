# connectors/connectors.py
# Módulo para conectar con Facebook API

import requests
from typing import Optional

class FacebookConnector:
    def __init__(self, token: str, page_id: str):
        """
        Inicializa el conector de Facebook.
        
        Args:
            token (str): Token de acceso de Facebook
            page_id (str): ID de la página de Facebook
        """
        self.token = token
        self.page_id = page_id
        self.base_url = "https://graph.facebook.com/v18.0"
    
    def publish_image(self, image_path: str, caption: str = "") -> Optional[dict]:
        """
        Publica una imagen en Facebook.
        
        Args:
            image_path (str): Ruta completa de la imagen
            caption (str): Descripción de la imagen (opcional)
        
        Returns:
            dict: Respuesta de Facebook (contiene post_id si es éxito)
            None: Si falló la publicación
        """
        try:
            # Abre la imagen
            with open(image_path, 'rb') as image_file:
                files = {'source': image_file}
                
                # Preparar parámetros para la API
                params = {
                    'access_token': self.token,
                    'caption': caption
                }
                
                # URL del endpoint
                url = f"{self.base_url}/{self.page_id}/photos"
                
                # Enviar POST a Facebook
                response = requests.post(url, files=files, params=params)
                
                # Retornar respuesta
                return response.json() if response.status_code == 200 else None
        
        except FileNotFoundError:
            print(f"Error: Imagen no encontrada en {image_path}")
            return None
        except Exception as e:
            print(f"Error al publicar: {str(e)}")
            return None