# Text to Speech

Estos ejemplos convierten texto en un archivo de audio MP3 usando servicios de
texto a voz disponibles desde Python.

## Instalacion

```bash
pip install gTTS edge-tts
```

## Ejecucion

Ejemplo con gTTS:

```bash
python 1_gtts.py
```

Este programa utiliza una voz de Google Translate y crea
`audio_gtts.mp3`.

Ejemplo con edge-tts:

```bash
python 2_edge_tts.py
```

Este programa utiliza la voz neuronal `es-MX-JorgeNeural` y crea
`audio_edge_tts.mp3`.

Ejemplo local multiplataforma:

```bash
python 3_local_tts.py
```

Este programa utiliza una voz española instalada en el sistema y crea
`audio_local.mp3`. No necesita Internet ni una API key. Requiere `ffmpeg`.

- macOS: utiliza el comando `say`.
- Windows: utiliza las voces de Windows mediante PowerShell.

## Son gratuitos y sin limites?

Los tres ejemplos son gratuitos y no requieren una API key. `gTTS` y `edge-tts`
necesitan Internet y pueden limitar solicitudes. El tercer ejemplo funciona
localmente y su limite depende de los recursos de la computadora.

### Limites de gTTS

- Acepta 100 caracteres por solicitud interna, pero divide automaticamente los
  textos largos.
- Google no publica una cuota diaria oficial para este uso.

### Limites de edge-tts

- La biblioteca divide internamente el texto en fragmentos de hasta 4096
  bytes. Esto no equivale necesariamente a 4096 caracteres, porque algunos
  caracteres ocupan varios bytes.
- No se publica una cuota oficial de solicitudes o caracteres por dia para
  este acceso al servicio de Microsoft Edge.
- Microsoft puede limitar conexiones, rechazar un volumen elevado o modificar
  el servicio.
- Solo admite las opciones de voz, velocidad, volumen y tono permitidas por

  Microsoft Edge; no admite SSML personalizado libre.

Por ello, son apropiados para aprendizaje, pruebas y proyectos pequeños, pero
no se debe asumir que ofrecen un servicio gratuito e ilimitado para una
aplicacion en produccion. Ambos requieren conexion a Internet.

Documentacion:

- [gTTS]
- [edge-tts]

[gTTS]: https://gtts.readthedocs.io/
[edge-tts]: https://github.com/rany2/edge-tts
