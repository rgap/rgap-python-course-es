"""Convierte texto a voz usando edge-tts."""

import asyncio

import edge_tts


texto = "Hola, este es un ejemplo usando la voz de Jorge de México."

archivo_audio = "audio_edge_tts.mp3"

tts = edge_tts.Communicate(
    text=texto,
    voice="es-MX-JorgeNeural",
    rate="+0%",
    volume="+0%",
    pitch="+0Hz",
)

asyncio.run(tts.save(archivo_audio))

print(f"Audio guardado en {archivo_audio}")
