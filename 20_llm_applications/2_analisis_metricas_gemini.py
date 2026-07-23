"""Ejemplo de un prompt estructurado para analizar metricas."""

import os
from getpass import getpass

from google import genai


# Metricas escritas directamente como texto en formato JSON.
metricas_json = """
{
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
}
"""

api_key = os.getenv("GEMINI_API_KEY") or getpass("API key de Gemini: ")
cliente = genai.Client(api_key=api_key)

prompt = f"""
ROLE:
Eres un analista de datos que explica resultados mediante historias sencillas.

TASK:
Analiza la media, la desviacion estandar, el minimo y el maximo de cada metrica.
Convierte los resultados en una historia que explique los valores tipicos, la
variabilidad y los datos que llaman la atencion. No inventes cifras ni causas.

CONTEXT:
El usuario proporciono estas metricas en formato JSON:
{metricas_json}

FORMAT:
- Escribe un titulo breve.
- Cuenta la historia en tres parrafos.
- Usa un lenguaje facil de entender.
- Menciona las cifras mas importantes.
- Termina con una recomendacion concreta.
"""

respuesta = cliente.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
)

print("\nHistoria de las metricas:")
print(respuesta.text)
