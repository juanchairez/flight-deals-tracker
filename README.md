# Flight Deal Tracker - Python

Herramienta en Python para consultar rutas y precios objetivo, buscar ofertas de vuelos y enviar alertas cuando se encuentra un precio por debajo del umbral configurado.

## Estructura del proyecto

- `main.py`: Orquesta el flujo principal de consulta, comparación de precios y envío de notificaciones.
- `data_manager.py`: Gestiona la lectura y actualización de los datos de rutas y precios objetivo.
- `flight_search.py`: Realiza las consultas a la API de búsqueda de vuelos.
- `flight_data.py`: Estructura y representa la información relevante de los vuelos encontrados.
- `notification_manager.py`: Envía las alertas cuando se detecta una oferta válida.

## Requisitos y configuración

1. Clona el repositorio e instala las dependencias necesarias (por ejemplo, `requests` y `python-dotenv` si cargas variables desde un archivo local):

   ```bash
   git clone <URL_DEL_REPOSITORIO>
   cd <NOMBRE_DEL_REPOSITORIO>
   pip install -r requirements.txt
