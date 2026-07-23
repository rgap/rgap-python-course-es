"""Convierte texto a voz usando gTTS."""

from gtts import gTTS


texto = "Hola, este es un ejemplo usando gTTS"

tts = gTTS(text=texto, lang="es")

archivo_audio = "audio_gtts.mp3"

tts.save(archivo_audio)

print(f"Audio guardado en {archivo_audio}")
