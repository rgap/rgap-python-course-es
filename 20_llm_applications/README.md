# Uso de la API de Gemini

Script sencillo que envia una pregunta a la API de Gemini y muestra la respuesta.

## Instalacion

```bash
pip install google-genai fastapi uvicorn
```

## Ejecucion

Pregunta sencilla:

```bash
python 1_api_gemini.py
```

Historia basada en metricas JSON incluidas en el script:

```bash
python 2_analisis_metricas_gemini.py
```

Backend FastAPI que recibe las metricas mediante una peticion HTTP:

```bash
export GEMINI_API_KEY="tu_api_key"
uvicorn 3_analisis_metricas_fastapi:app --reload
```

El comando se debe ejecutar dentro de la carpeta `20_llm_applications`. La
documentacion interactiva estara disponible en `http://127.0.0.1:8000/docs`.

Ejemplo de peticion:

```bash
curl -X POST http://127.0.0.1:8000/analizar \
  -H "Content-Type: application/json" \
  -d '{
    "ventas_diarias": {
      "media": 86.4,
      "desviacion_estandar": 12.7,
      "minimo": 65,
      "maximo": 110
    },
    "clicks_por_usuario": {
      "media": 8.2,
      "desviacion_estandar": 3.1,
      "minimo": 2,
      "maximo": 17
    },
    "minutos_sitio": {
      "media": 9.6,
      "desviacion_estandar": 2.4,
      "minimo": 4.5,
      "maximo": 15.8
    }
  }'
```

El programa solicita:

- la API key de Gemini, si no existe `GEMINI_API_KEY`;
- una pregunta para enviar al modelo.

Tambien puedes configurar la API key antes de ejecutar el script:

```bash
export GEMINI_API_KEY="tu_api_key"
python 1_api_gemini.py
```
