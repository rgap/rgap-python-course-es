# El espacio de nombres global contiene variables y funciones definidas en el nivel superior de un modulo o script.
# Este espacio de nombres se crea cuando se carga un modulo y permanece en existencia hasta que la script termina.

x = "variable global"  # Una variable en el espacio de nombres global.

def global_function():
    pass  # Una funcion en el espacio de nombres global.

# La funcion `dir()` sin argumentos muestra el espacio de nombres global.
print(dir())  # Lista todos los variables globales y funciones.
