"""Reduce la calidad de un archivo PDF.

Usage:
  1_reducir_calidad_pdf.py <entrada> [--dpi=<dpi>] [--calidad=<calidad>]

Opciones:
  --dpi=<dpi>            Resolucion de las paginas [default: 100].
  --calidad=<calidad>    Calidad JPEG de 1 a 100 [default: 50].

Ejemplo:
  python 1_reducir_calidad_pdf.py original.pdf --calidad=40

Instalacion:
  pip install docopt pymupdf
"""

import os

import pymupdf
from docopt import docopt


def reducir_calidad(entrada, salida, dpi, calidad):
    """Convierte las paginas a imagenes JPEG de menor calidad."""
    pdf_original = pymupdf.open(entrada)
    pdf_reducido = pymupdf.open()

    escala = dpi / 72
    matriz = pymupdf.Matrix(escala, escala)

    for pagina in pdf_original:
        imagen = pagina.get_pixmap(matrix=matriz, alpha=False)
        imagen_jpeg = imagen.tobytes("jpeg", jpg_quality=calidad)

        nueva_pagina = pdf_reducido.new_page(
            width=pagina.rect.width,
            height=pagina.rect.height,
        )
        nueva_pagina.insert_image(nueva_pagina.rect, stream=imagen_jpeg)

    pdf_reducido.save(salida, garbage=4, deflate=True)
    pdf_original.close()
    pdf_reducido.close()


argumentos = docopt(__doc__)

dpi = int(argumentos["--dpi"])
calidad = int(argumentos["--calidad"])
entrada = argumentos["<entrada>"]

nombre, extension = os.path.splitext(entrada)
salida = f"{nombre}_output{extension}"

if dpi <= 0:
    raise ValueError("El valor de --dpi debe ser mayor que 0")

if not 1 <= calidad <= 100:
    raise ValueError("El valor de --calidad debe estar entre 1 y 100")

reducir_calidad(
    entrada,
    salida,
    dpi,
    calidad,
)

print("PDF guardado en:", salida)
