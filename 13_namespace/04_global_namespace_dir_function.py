# En este script, se llama la funcion `dir()` sin argumentos, lo que lista todos los nombres en el espacio de nombres (namespace) actual (global).
# El espacio de nombres global contiene variables, funciones y otros objetos definidos al nivel superior de tu script o modulo.

# Ejemplo del contenido del espacio de nombres global:
x = "variable global"  # Una variable de cadena definida al nivel superior.
def global_function():  # Una funcion tambien se define en el nivel superior.
    pass  # La funcion no hace nada.

# La siguiente linea lista todos los nombres definidos globales en este script.
print(dir())  # Muestra las listas de todas las objetos disponibles en la nube global actual.


# El resultado:
# ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'funcion_global', 'x']

# Items importantes en el resultado:
# __annotations__: Un diccionario que almacena anotaciones de tipo para variables o funciones, si alguna estan definidas.
# El modulo __builtins__ contiene todos los objetos predefinidos de Python, similar a lo que se muestra por `dir(__builtins__)`.
# La ruta al archivo bytecode compilado (.pyc) del modulo si existe.
# __doc__: Es el docstring actual del modulo, que es `None` o la cadena si has definido documentacion para el modulo.
# __file__: Es la ruta al script o archivo de modulo.
# El loader usado para cargar el modulo.
# El nombre del modulo (generalmente `__main__` cuando se ejecuta directamente la script).
# La nombre de paquete del modulo, o `None` si no es parte de un paquete.
# La especificacion de importacion del modulo.
# La funcion definida en el espacio de nombres global `global_function`.
# El variable `x`, que se define en el espacio de nombres global y esta almacenando el valor "variable global".

# La funcion `dir()` cuando se usa sin argumentos muestra estos nombres que estan presentes en el espacio de nombres global.