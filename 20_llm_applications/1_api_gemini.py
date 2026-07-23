"""Ejemplo sencillo de uso de la API de Gemini."""

import os
from getpass import getpass

from google import genai


api_key = os.getenv("GEMINI_API_KEY") or getpass("API key de Gemini: ")
cliente = genai.Client(api_key=api_key)

prompt = input("Escribe tu pregunta: ")

respuesta = cliente.models.generate_content(
    model="gemini-3.5-flash",
    contents=prompt,
)

print("\nRespuesta:")
print(respuesta.text)
