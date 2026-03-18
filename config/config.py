# config/config.py
# Módulo de configuración centralizada

CONFIG = {
    # Rutas
    "fuente": r"C:\Users\renso\Pictures\fotos_renso\sm\repo",
    "destino": r"C:\Users\renso\Pictures\fotos_renso\sm\backup",
    "logs": r"C:\Users\renso\Pictures\fotos_renso\sm\logs",
    
    # Facebook API
    "facebook_token": "",
    "facebook_page_id": "",
    
    # Parámetros
    "intervalo_minimo_horas": 2,
}


if __name__ == "__main__":
    print(CONFIG)