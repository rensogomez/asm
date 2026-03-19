# SM Auto-Publish

Automatiza publicaciones en Facebook cargando imágenes en una carpeta local.

## Características

- ✅ Monitoreo automático de carpeta
- ✅ Publicación automática en Facebook
- ✅ Cola FIFO de imágenes
- ✅ Intervalo configurable entre publicaciones
- ✅ Logging detallado
- ✅ Arquitectura modular y escalable

## Estructura del Proyecto

```
src/
  ├── main.py                 # Orquestador principal
  ├── config/
  │   └── config.py          # Configuración centralizada
  ├── watchers/
  │   └── watchers.py        # Monitoreo de carpeta
  ├── connectors/
  │   └── connectors.py      # Conexión a Facebook API
  ├── strategies/
  │   └── strategies.py      # Estrategias de publicación
  ├── factory/
  │   └── factory.py         # Factory pattern para estrategias
  └── utils/
      └── utils.py           # Logging y utilidades
```

## Requisitos

- Python 3.8+
- requests

## Instalación

1. Clonar el repositorio:
```bash
git clone https://github.com/rensogomez/asm.git
cd asm
```

2. Instalar dependencias:
```bash
pip install -r requirements.txt
```

## Configuración

Editar `src/config/config.py`:

```python
CONFIG = {
    "fuente": r"C:\ruta\a\carpeta\origen",
    "destino": r"C:\ruta\a\carpeta\backup",
    "logs": r"C:\ruta\a\carpeta\logs",
    "facebook_token": "tu_token_aqui",
    "facebook_page_id": "tu_page_id_aqui",
    "intervalo_minimo_horas": 2,
}
```

**Obtener credenciales Facebook:**
1. Ir a [Facebook Developers](https://developers.facebook.com/)
2. Crear aplicación
3. Generar token de acceso
4. Obtener Page ID

## Uso

```bash
cd src
python main.py
```

El programa:
1. Monitorea la carpeta `fuente` cada 5 segundos
2. Encola imágenes encontradas (FIFO)
3. Publica la primera imagen si cumple intervalo mínimo
4. Mueve imagen a `destino` después de publicar
5. Registra todo en `logs/app.log`

## Flujo

```
Carpeta origen
     ↓
Detectar imagen
     ↓
Encolar (FIFO)
     ↓
¿Intervalo mínimo? → No → Esperar
     ↓ Sí
Obtener estrategia (Factory)
     ↓
Ejecutar publicación
     ↓
¿Éxito? → Sí → Mover a destino
     ↓ No
Reintentar
```

## Logs

Los logs se guardan en la ruta configurada. Cada línea incluye:
- Timestamp
- Nombre de aplicación
- Nivel (DEBUG, INFO, WARNING, ERROR)
- Mensaje

## Notas

- Las imágenes soportadas: `.jpg`, `.png`
- El intervalo mínimo evita spam
- FIFO: primero entra, primero sale
- La cola persiste en memoria durante ejecución

## Próximos pasos

- [ ] Soporte para videos
- [ ] Soporte para carruseles
- [ ] BD para persistencia de logs
- [ ] Dashboard web
- [ ] Múltiples páginas

## Licencia

MIT
