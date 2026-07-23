"""Convierte texto en español a MP3 en macOS o Windows."""

import platform
import subprocess


texto = (
    "Hola, este es un ejemplo de texto a voz que funciona de forma local "
    "en macOS y Windows, sin conexion a Internet."
)
sistema = platform.system()
archivo_audio = "audio_local.mp3"

if sistema == "Darwin":
    audio_temporal = "audio_temporal.aiff"
    subprocess.run(
        ["say", "-v", "Paulina", "-o", audio_temporal, texto],
        check=True,
    )

elif sistema == "Windows":
    audio_temporal = "audio_temporal.wav"
    comando = f"""
    Add-Type -AssemblyName System.Speech
    $voz = New-Object System.Speech.Synthesis.SpeechSynthesizer
    $espanol = $voz.GetInstalledVoices() | Where-Object {{
        $_.VoiceInfo.Culture.Name -like 'es-*'
    }} | Select-Object -First 1
    $voz.SelectVoice($espanol.VoiceInfo.Name)
    $voz.SetOutputToWaveFile('{audio_temporal}')
    $voz.Speak('{texto}')
    """
    subprocess.run(["powershell", "-Command", comando], check=True)

else:
    raise RuntimeError("Este ejemplo solo funciona en macOS y Windows")

subprocess.run(
    ["ffmpeg", "-y", "-loglevel", "error", "-i", audio_temporal, archivo_audio],
    check=True,
)

print(f"Audio guardado en {archivo_audio}")
