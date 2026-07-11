# Esta funcion suma dos numeros y devuelve el resultado.
# La funcion tiene un docstring que proporciona los siguientes detalles:

# 1. Una breve descripcion de lo que hace la funcion.
#    En este caso, menciona que la funcion suma dos numeros.

# 2. La seccion 'Parameters':
#    - Enumera cada parametro que recibe la funcion,
#      junto con una breve descripcion y su tipo esperado.
#    - Aqui, 'a' y 'b' son los parametros, ambos esperados a ser enteros.

# 3. La seccion 'Returns':
#    - Describe el tipo y proposito del valor que devuelve la funcion.
#    - En esta funcion, el valor de retorno es un entero que representa
#      la suma de 'a' y 'b'.

# 4. Notas adicionales:
#    - El docstring podria incluir informacion adicional sobre el comportamiento de la funcion.
#    - Por ejemplo, podria mencionar si la funcion no realiza validacion
#      de errores en las entradas.


def add(a, b):
    """
    Suma dos numeros y devuelve el resultado.

    Parameters:
    a (int): El primer numero a sumar.
    b (int): El segundo numero a sumar.

    Returns:
    int: La suma de los dos numeros.

    Esta funcion simplemente suma las dos entradas sin validar errores.
    """
    return a + b


# Ejemplo de uso: suma 2 y 3, y imprime el resultado (debe ser 5)
print(add(2, 3))
