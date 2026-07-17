# Uso de la API de Gemini

Script sencillo que envia una pregunta a la API de Gemini y muestra la respuesta.

## Instalacion

```bash
pip install google-genai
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

El programa solicita:

- la API key de Gemini, si no existe `GEMINI_API_KEY`;
- una pregunta para enviar al modelo.

Tambien puedes configurar la API key antes de ejecutar el script:

```bash
export GEMINI_API_KEY="tu_api_key"
python 1_api_gemini.py
```
