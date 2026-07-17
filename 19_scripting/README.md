# Reducir la calidad de un PDF

Script que reduce la calidad de un archivo PDF usando `docopt` y `PyMuPDF`.

## Instalacion

```bash
pip install docopt pymupdf
```

## Ejecucion

```bash
python reducir_calidad_pdf.py original.pdf
```

El resultado se guarda automaticamente como:

```text
original_output.pdf
```

Tambien puedes indicar la resolucion y la calidad JPEG:

```bash
python reducir_calidad_pdf.py original.pdf --dpi=90 --calidad=40
```

- `--dpi`: resolucion de las paginas. El valor predeterminado es `100`.
- `--calidad`: calidad JPEG entre `1` y `100`. El valor predeterminado es `50`.
