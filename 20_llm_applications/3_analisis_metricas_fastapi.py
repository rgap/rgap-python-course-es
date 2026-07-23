"""API sencilla para analizar metricas con Gemini."""

import json
import os

from fastapi import FastAPI
from google import genai


app = FastAPI()

api_key = os.getenv("GEMINI_API_KEY")
cliente = genai.Client(api_key=api_key)


@app.post("/analizar")
def analizar_metricas(metricas: dict):
    metricas_json = json.dumps(metricas, indent=2)

    prompt = f"""
    Eres un analista de datos que explica resultados mediante historias sencillas.

    Analiza la media, la desviacion estandar, el minimo y el maximo de cada
    metrica. Explica los valores tipicos, la variabilidad y los datos que llaman
    la atencion. No inventes cifras ni causas.

    Metricas:
    {metricas_json}

    Escribe un titulo, tres parrafos y una recomendacion concreta.
    """

    respuesta = cliente.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )

    return {"historia": respuesta.text}
