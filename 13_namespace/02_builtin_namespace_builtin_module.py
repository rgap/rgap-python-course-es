# Este codigo se genera llamando a `dir(__builtins__)` en Python.
# El `__builtins__` es un modulo en Python que contiene una coleccion de funciones, constantes y excepciones predefinidas.
# Estas son disponibles globalmente en tu codigo Python sin la necesidad de importarlos explicitamente.

# La lista incluye:
# Excepciones built-in: Errores como `ArithmeticError`, `IndexError`, `ZeroDivisionError`, etc., que se utilizan para manejar excepciones durante el tiempo de ejecucion.
# Constantes built-in: Constantes como `True`, `False`, `None`, etc., que son globalesmente disponibles.
# Funciones built-in: Funciones como `print()`, `abs()`, `input()`, etc., que proporcionan operaciones fundamentales y estan siempre accesibles.

# Elementos clave a tener en cuenta:
# Manejo de excepciones: Clases como `TypeError`, `ValueError` y `KeyError` son criticas para gestionar errores y controlar el flujo del programa durante la ejecucion.
# Funciones: Funciones como `len()`, `range()`, `map()` y `filter()` te permiten realizar operaciones comunes sobre estructuras de datos.
# Constantes: `True`, `False` y `None` son valores booleanos y un constante especial que representa cero o valor nulo.

# Ejemplo: Utilizando `print()` (que es una funcion integrada) para mostrar texto en la pantalla:
print("Hola, Mundo!")  # Hola, Mundo!

# Usando `dir(__builtins__)`, podemos explorar todos estos nombres de las buenas funciones y su disponibilidad en Python.
print(dir(__builtins__))  # Esta lista todas las palabras clave en el espacio de nombres buenas.
